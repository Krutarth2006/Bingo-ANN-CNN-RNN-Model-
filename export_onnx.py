import os
import torch
from models.cnn_detector import CNNFeatureExtractor

def export_to_onnx():
    project_dir = os.path.dirname(os.path.abspath(__file__))
    weights_path = os.path.join(project_dir, "models", "cnn_weights.pth")
    output_path = os.path.join(project_dir, "models", "cnn_model.onnx")

    print("[ONNX Exporter] Initializing PyTorch CNNFeatureExtractor model...")
    model = CNNFeatureExtractor(weights_path=weights_path if os.path.exists(weights_path) else None)
    model.eval()

    dummy_input = torch.randn(1, 3, 224, 224, dtype=torch.float32)

    input_names = ["input_image"]
    output_names = ["custom_logits", "imagenet_logits", "embedding"]

    print(f"[ONNX Exporter] Exporting PyTorch graph to ONNX model: {output_path}")
    torch.onnx.export(
        model,
        dummy_input,
        output_path,
        export_params=True,
        input_names=input_names,
        output_names=output_names
    )

    size_bytes = os.path.getsize(output_path)
    print(f"✅ [ONNX Exporter] Successfully generated ONNX model ({size_bytes} bytes)!")

if __name__ == "__main__":
    export_to_onnx()
