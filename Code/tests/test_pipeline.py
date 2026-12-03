"""
AgriGuard Test Suite: End-to-End Pipeline & 44-Class YOLO26m Verification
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
        self.wheat_sample_path = os.path.join(base_dir, "app", "static", "samples", "wheat_yellow_rust.jpg")
        self.rice_sample_path = os.path.join(base_dir, "app", "static", "samples", "rice_blight.jpg")
        self.detector = YOLOCropDetector()
        self.agent = AgriGuardChatAgent()

    def test_yolo_weights_loaded(self):
        """Verify trained 44-class YOLO26m PyTorch and ONNX weights exist and are loaded."""
        weights_path = os.path.join(base_dir, "model", "weights", "best.pt")
        onnx_path = os.path.join(base_dir, "model", "weights", "yolo_crop_disease.onnx")
        self.assertTrue(os.path.exists(weights_path), "Trained best.pt model missing!")
        self.assertTrue(os.path.exists(onnx_path), "Exported ONNX model missing!")
        self.assertEqual(len(self.detector.get_supported_classes()), 44)
        self.assertEqual(self.detector.imgsz, 640)

    def test_yolo_lesion_detection_multi_crop(self):
        """Verify YOLO detects lesions across Wheat, Rice, and Tomato with positive severity."""
        for p, expected_crop_word in [
            (self.wheat_sample_path, "Wheat"),
            (self.rice_sample_path, "Rice"),
            (self.sample_img_path, "Tomato"),
        ]:
            self.assertTrue(os.path.exists(p), f"Missing sample: {p}")
            res = self.detector.detect_lesions(p)
            self.assertIn("detections", res)
            self.assertGreater(len(res["detections"]), 0)
            self.assertIn(expected_crop_word, res["primary_diagnosis"])
            self.assertGreater(res["severity_percentage"], 0.0)
            self.assertTrue(res["annotated_image_b64"].startswith("data:image/jpeg;base64,"))

    def test_onnx_runtime_parity(self):
        """Verify OpenCV DNN ONNX backend works independently of PyTorch."""
        onnx_det = YOLOCropDetector(weights_path=os.path.join(base_dir, "model", "weights", "yolo_crop_disease.onnx"))
        self.assertEqual(onnx_det.backend, "opencv_onnx")
        res = onnx_det.detect_lesions(self.wheat_sample_path)
        self.assertIn("Wheat", res["primary_diagnosis"])

    def test_conversational_chat_agent(self):
        """Verify multimodal agent returns diagnosis and IPM safety advice without Wheat override."""
        reply = self.agent.process_consultation("Diagnose my wheat leaf", image_input=self.wheat_sample_path)
        self.assertIn("response_text", reply)
        self.assertIn("annotated_image_b64", reply)
        self.assertEqual(reply["detection_meta"]["crop"], "Wheat")
        self.assertIn("Integrated Pest Management", reply["response_text"])
        self.assertIn("Pre-Harvest Interval", reply["response_text"])

    def test_conversational_text_qa(self):
        """Verify text-only consultation (knapsack dosage calculation)."""
        reply = self.agent.process_consultation("How do I calculate chemical dosage for a 15-liter backpack sprayer?")
        self.assertIn("Knapsack Sprayer", reply["response_text"])
        self.assertIn("Mancozeb", reply["response_text"])

    def test_all_44_classes_mapped_to_ipm(self):
        """Verify every dataset class resolves cleanly to a valid IPM advisory."""
        for label in self.detector.get_supported_classes():
            kb_key, _ = resolve_disease_key(label)
            self.assertIn(kb_key, DISEASE_KNOWLEDGE_BASE)
            adv = get_ipm_advisory(label, 0.12)
            self.assertIn("organic_biocontrol", adv)
            self.assertIn("chemical_control", adv)
            self.assertIn("dosage", adv)


if __name__ == "__main__":
    unittest.main()
