from flask import Flask, request, render_template, send_from_directory
import os
import numpy as np
from ultralytics import YOLO
from utils import display_save_result

app = Flask(__name__, static_folder="static", template_folder="templates")


UPLOAD_FOLDER = 'static/uploads'
OUTPUT_FOLDER = 'static/outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
model = YOLO('yolov8n.pt')

@app.route('/', methods=['GET', 'POST'])
def index():
    result_img = None
    summary = ""
    if request.method == 'POST':
        file = request.files['image']
        if file:
            filename = file.filename
            in_path = os.path.join(UPLOAD_FOLDER, filename)
            out_path = os.path.join(OUTPUT_FOLDER, f"result_{filename}")
            file.save(in_path)
            # YOLOv8 detection
            results = model(in_path)
            display_save_result(results[0], out_path)
            result_img = f"result_{filename}"

            # Generate summary string from detections
            boxes = results[0].boxes
            if boxes and hasattr(boxes, 'cls'):
                cls = boxes.cls.cpu().numpy()
                unique, counts = np.unique(cls, return_counts=True)
                names = results[0].names
                summary = ", ".join([
                    f"{int(counts[i])} {names[int(unique[i])]}{'s' if counts[i] > 1 else ''}" 
                    for i in range(len(unique))
                ])
            if not summary:
                summary = "No objects detected."
    return render_template('index.html', result_img=result_img, summary=summary)

@app.route('/static/outputs/<path:filename>')
def outputs(filename):
    return send_from_directory(OUTPUT_FOLDER, filename)

if __name__ == "__main__":
    app.run(debug=True)
