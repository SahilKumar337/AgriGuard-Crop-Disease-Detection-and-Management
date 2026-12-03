import argparse
import json
import os
import shutil
import cv2
import numpy as np
import torch
import yaml
from ultralytics import YOLO


def train_yolo_model(
    data_yaml: str = "Data/agriguard_dataset/dataset.yaml",
    base_model: str = "yolo26m.pt",
    epochs: int = 25,
    batch: int = 12,
    imgsz: int = 640,
    workers: int = 4,
    project: str = "scratch_check/yolo_runs",
    name: str = "agriguard_yolo26m",
    resume_from: str = None,
):
    print(f"Starting AgriGuard YOLO training | base={base_model} | epochs={epochs} | imgsz={imgsz} | batch={batch} | workers={workers}")
    if not os.path.exists(data_yaml):
        raise FileNotFoundError(f"Dataset YAML not found: {data_yaml}")

    with open(data_yaml, "r", encoding="utf-8") as f:
        ds_cfg = yaml.safe_load(f)

    device = 0 if torch.cuda.is_available() else "cpu"
    abs_project = os.path.abspath(project)

    if resume_from and os.path.exists(resume_from):
        print(f"Resuming checkpoint: {resume_from}")
        ckpt = torch.load(resume_from, map_location="cpu", weights_only=False)
        for container in [ckpt.get("train_args"), getattr(ckpt.get("model"), "args", None)]:
            if isinstance(container, dict):
                container["workers"] = workers
                container["batch"] = batch
                container["epochs"] = epochs
        torch.save(ckpt, resume_from)
        del ckpt
        model = YOLO(resume_from)
        model.train(resume=True, device=device, workers=workers, batch=batch)
    else:
        weights_src = base_model
        cached_src = os.path.join("scratch_check", "weights_test", os.path.basename(base_model))
        if not os.path.exists(weights_src) and os.path.exists(cached_src):
            weights_src = cached_src
        model = YOLO(weights_src)
        model.train(
            data=os.path.abspath(data_yaml),
            epochs=epochs,
            imgsz=imgsz,
            batch=batch,
            device=device,
            workers=workers,
            project=abs_project,
            name=name,
            exist_ok=True,
            pretrained=True,
            cos_lr=True,
            close_mosaic=5,
            patience=10,
            amp=True,
            cache=False,
            hsv_h=0.015,
            hsv_s=0.5,
            hsv_v=0.35,
            degrees=10.0,
            translate=0.1,
            scale=0.5,
            fliplr=0.5,
            flipud=0.1,
            mosaic=1.0,
            mixup=0.1,
            copy_paste=0.1,
            verbose=True,
        )

    weights_dir = os.path.join("Code", "model", "weights")
    os.makedirs(weights_dir, exist_ok=True)
    save_dir = str(model.trainer.save_dir)
    best_pt_src = os.path.join(save_dir, "weights", "best.pt")
    best_pt_dst = os.path.join(weights_dir, "best.pt")
    shutil.copy2(best_pt_src, best_pt_dst)

    # Validate final best checkpoint on val split
    best_model = YOLO(best_pt_dst)
    val_res = best_model.val(data=os.path.abspath(data_yaml), imgsz=imgsz, batch=batch, workers=0, verbose=False)

    # Export ONNX opset=12 for portable OpenCV DNN / Render CPU deployment
    exported_onnx = best_model.export(format="onnx", imgsz=imgsz, opset=12, simplify=False, verbose=False)
    onnx_dst = os.path.join(weights_dir, "yolo_crop_disease.onnx")
    if os.path.abspath(exported_onnx) != os.path.abspath(onnx_dst):
        shutil.copy2(exported_onnx, onnx_dst)

    # Sanity-verify OpenCV DNN ONNX graph compatibility
    net = cv2.dnn.readNetFromONNX(onnx_dst)
    dummy = np.zeros((imgsz, imgsz, 3), dtype=np.uint8)
    blob = cv2.dnn.blobFromImage(dummy, 1.0 / 255.0, (imgsz, imgsz), swapRB=True, crop=False)
    net.setInput(blob)
    onnx_out = net.forward()

    pt_mb = os.path.getsize(best_pt_dst) / (1024 * 1024)
    onnx_mb = os.path.getsize(onnx_dst) / (1024 * 1024)

    class_names = ds_cfg["names"]
    if isinstance(class_names, dict):
        class_list = [class_names[i] for i in sorted(class_names)]
    else:
        class_list = list(class_names)

    metrics = {
        "model_architecture": f"Ultralytics YOLO26m ({epochs}-Epoch Multi-Crop {len(class_list)} Classes)",
        "architecture": f"Ultralytics {os.path.splitext(os.path.basename(base_model))[0].upper()}",
        "dataset": os.path.basename(os.path.dirname(data_yaml)),
        "epochs_trained": epochs,
        "imgsz": imgsz,
        "num_classes": len(class_list),
        "precision": round(float(val_res.box.mp), 4),
        "recall": round(float(val_res.box.mr), 4),
        "mAP50": round(float(val_res.box.map50), 4),
        "mAP50_95": round(float(val_res.box.map), 4),
        "weights_pt_mb": round(pt_mb, 2),
        "weights_onnx_mb": round(onnx_mb, 2),
        "onnx_output_shape": list(onnx_out.shape),
        "classes": class_list,
    }
    metrics_path = os.path.join(weights_dir, "yolo_metrics.json")
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    print("\n=== AgriGuard YOLO Training & Export Summary ===")
    print(json.dumps({k: v for k, v in metrics.items() if k != "classes"}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train AgriGuard YOLO Crop Disease Detector")
    parser.add_argument("--data", default="Data/agriguard_dataset/dataset.yaml")
    parser.add_argument("--model", default="yolo26m.pt")
    parser.add_argument("--epochs", type=int, default=25)
    parser.add_argument("--batch", type=int, default=12)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--resume-from", default=None)
    args = parser.parse_args()
    train_yolo_model(
        data_yaml=args.data,
        base_model=args.model,
        epochs=args.epochs,
        batch=args.batch,
        imgsz=args.imgsz,
        workers=args.workers,
        resume_from=args.resume_from,
    )
