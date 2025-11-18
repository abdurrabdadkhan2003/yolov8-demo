import os
from ultralytics import YOLO
from utils import display_save_result

# Filename must match what’s in /data
IMAGE_NAME = 'sample.jpg'
img_path = os.path.join('data', IMAGE_NAME)
output_path = os.path.join('outputs', 'result.jpg')

# Load YOLOv8 model
model = YOLO('yolov8n.pt')

# Run inference
results = model(img_path)

# Visualize and save result
display_save_result(results[0], output_path)
