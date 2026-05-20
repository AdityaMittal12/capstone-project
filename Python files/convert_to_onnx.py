import torch
#import onnxruntime as ort
from ultralytics import YOLO

# Load your YOLOv8 Nano model
# model = YOLO(r"D:\Projects\SLT\Flask App\best.pt")
model = YOLO("C:/Users/Harshit/Desktop/Face Liveness Detection/runs/detect/train/weights/best.pt")

model.export(format="onnx")

"""
# Set the model to evaluation mode
model.model.eval()

# Dummy input tensor for the export (adjust size if necessary)
dummy_input = torch.randn(1, 3, 640, 640)

# Export the model to ONNX format
torch.onnx.export(
    model.model, 
    dummy_input, 
    "yolov8n.onnx", 
    opset_version=11, 
    export_params=True, 
    do_constant_folding=True, 
    input_names=['input'],        # Name of the input tensor
    output_names=['boxes', 'objectness', 'class_scores']  # Named output tensors
)
"""