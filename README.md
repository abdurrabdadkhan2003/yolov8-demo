# YOLOv8 Object Detection App

Run real-time object detection on images using **YOLOv8** (Ultralytics) with a modern, dark neon web UI powered by Flask.

---

## 🚀 Features

- Upload any image and instantly see detected objects: bounding boxes, labels, counts.
- Automatic result summary (e.g. “12 persons, 9 cars, 7 traffic lights”).
- Neon/dark-themed interface (CSS included, easy to customize).
- Modular code (easy to expand with batch, API, or more models).

---

## 🗂️ Directory Structure

yolov8-demo/
│
├── app.py # Flask backend (main server)
├── utils.py # Helper for image save/plot
├── yolov8n.pt # YOLOv8 model weights
├── requirements.txt # All dependencies
│
├── static/
│ ├── style.css # Dark neon CSS
│ ├── uploads/ # Uploaded images (from web)
│ └── outputs/ # Detected result images (from web)
│
├── templates/
│ └── index.html # Web frontend (Flask)
│
├── data/
│ └── sample.jpg # Test image for CLI
│
├── outputs/ # CLI result images
├── src/ # (Optional: extra scripts, keep empty or modular utils here)
└── .gitignore # Python/env/output cache ignored

text

---

## 🧑‍💻 Usage

### 1. **Install dependencies**
pip install -r requirements.txt

text

### 2. **Run the Web App**
python app.py

text
- Visit [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser
- Upload an image, see detection and auto summary

### 3. **Run Object Detection from CLI**
python main.py

text
- Input: `/data/sample.jpg`
- Output: `/outputs/result.jpg`

---

## ✨ Example Output

**After upload and detection, you’ll see:**
- Result image with bounding boxes and labels
- Text summary:  
  _“12 persons, 9 cars, 7 traffic lights”_ (example)

---

## 📝 Interview/Portfolio Notes

- **Why modular?**  
  Code is split for clarity: web (app.py), CLI (main.py), utility/helper (utils.py), web template (index.html), styles (style.css).  
  This makes it super easy to expand (batch mode, more endpoints, UI tweaks).

- **Best practices:**  
  - Reproducible: one command setup  
  - Clean separation of data, code, results  
  - CSS and Python fully customizable

- **Expansion ideas:**  
  - Add batch detection, drag-drop, or prediction history  
  - Deploy to cloud (Heroku, Render, etc.)  
  - Add authentication, download buttons, more models!

---

## 🔧 Troubleshooting

- **CSS not loading:**  
  Move `app.py` to root, set:  
  `app = Flask(__name__, static_folder="static", template_folder="templates")`
- **FileNotFoundError:**  
  Check image path/names are correct.
- **OpenMP warning:**  
  (Safe to ignore; does not affect results.)

---

## 📦 Requirements

- Python 3.8+
- ultralytics (YOLOv8), flask, matplotlib, pillow, numpy

---

## 🏆 How to Present (for Interviews)

> "This project demonstrates real-world AI/ML deployment:  
> End-to-end object detection, modular code for both CLI and web,  
> full auto-generated results, and a modern user-facing interface."

---
