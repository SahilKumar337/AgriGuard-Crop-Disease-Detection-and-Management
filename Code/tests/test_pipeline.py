"""
AgriGuard Test Suite: End-to-End Pipeline & Real PlantDoc YOLO Verification
Course: CSE471 | AIML Engineering Pipeline
"""

import os
import sys
import unittest

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if base_dir not in sys.path:
    sys.path.append(base_dir)

from model.yolo_detector import YOLOCropDetector
from model.chat_agent import AgriGuardChatAgent
from model.ipm_engine import DISEASE_KNOWLEDGE_BASE, PLANTDOC_TO_IPM_MAP, get_ipm_advisory, resolve_disease_key


class TestAgriGuardYOLOPipeline(unittest.TestCase):

    def setUp(self):
        self.sample_img_path = os.path.join(base_dir, "app", "static", "samples", "tomato_early_blight.jpg")
        self.detector = YOLOCropDetector()
        self.agent = AgriGuardChatAgent()

    def test_yolo_weights_loaded(self):
        """Verify trained 29-class PlantDoc YOLO weights exist and are loaded."""
        weights_path = os.path.join(base_dir, "model", "weights", "best.pt")
        self.assertTrue(os.path.exists(weights_path), "Trained best.pt model missing!")
        self.assertIsNotNone(self.detector.yolo_model)
        self.assertEqual(len(self.detector.get_supported_classes()), 29)

    def test_yolo_lesion_detection_real_leaf(self):
        """Verify YOLO detects real PlantDoc lesions and computes severity."""
        self.assertTrue(os.path.exists(self.sample_img_path), "Real sample image missing!")
        res = self.detector.detect_lesions(self.sample_img_path)
        self.assertIn("detections", res)
        self.assertGreater(len(res["detections"]), 0)
        self.assertGreater(res["severity_percentage"], 0.0)
        self.assertTrue(res["annotated_image_b64"].startswith("data:image/jpeg;base64,"))

    def test_conversational_chat_agent(self):
        """Verify multimodal agent returns diagnosis and IPM safety advice."""
        reply = self.agent.process_consultation("Diagnose my crop leaf", image_input=self.sample_img_path)
        self.assertIn("response_text", reply)
        self.assertIn("annotated_image_b64", reply)
        self.assertIn("Integrated Pest Management", reply["response_text"])
        self.assertIn("Pre-Harvest Interval", reply["response_text"])

    def test_conversational_text_qa(self):
        """Verify text-only consultation (knapsack dosage calculation)."""
        reply = self.agent.process_consultation("How do I calculate chemical dosage for a 15-liter backpack sprayer?")
        self.assertIn("Knapsack Sprayer", reply["response_text"])
        self.assertIn("Mancozeb", reply["response_text"])

    def test_all_29_plantdoc_classes_mapped_to_ipm(self):
        """Verify every single PlantDoc class resolves to a valid IPM advisory."""
        for label in PLANTDOC_TO_IPM_MAP:
            kb_key, _ = resolve_disease_key(label)
            self.assertIn(kb_key, DISEASE_KNOWLEDGE_BASE)
            adv = get_ipm_advisory(label, 0.12)
            self.assertIn("organic_biocontrol", adv)
            self.assertIn("chemical_control", adv)
            self.assertIn("dosage", adv)


if __name__ == "__main__":
    unittest.main()
