import onnx

# Load the ONNX model
onnx_model = onnx.load('D:/Projects/LiveGuard/Copy files/best.onnx')

# Get model's graph
graph = onnx_model.graph

# Print input tensor names and shapes
for input_tensor in graph.input:
    print(f"Input name: {input_tensor.name}, shape: {input_tensor.type.tensor_type.shape}")

# Print output tensor names and shapes
for output_tensor in graph.output:
    print(f"Output name: {output_tensor.name}, shape: {output_tensor.type.tensor_type.shape}")
