# YOLOv8 + DeepSort Person Tracking API

This project is a **FastAPI application** for real-time video streaming with **person detection and tracking** using YOLOv8 and DeepSort.  
It provides a video feed endpoint `/video` with bounding boxes and persistent object IDs.

---

## Features

- Detects people in video streams using YOLOv8.  
- Tracks objects with DeepSort, assigning a unique ID to each person.  
- Streams video via FastAPI (`multipart/x-mixed-replace`), viewable in a browser.

---

## Technologies

- Python 3.11  
- [FastAPI](https://fastapi.tiangolo.com/)  
- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)  
- [DeepSort Realtime](https://github.com/levan92/deep_sort_realtime)  
- OpenCV (`opencv-python-headless`)  

---

## Installation

### 1. Clone the repository
```bash
git clone <REPO_URL>
cd <PROJECT_FOLDER>
```

### 2. (Optional) Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

### 3. Install Python dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the application
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

### 5. Access the video stream
Open in browser:  
```
http://localhost:8000/video
```

---

## Docker

You can also run the project using Docker:

**Build the Docker image:**
```bash
docker build -t person-tracker .
```

**Run the container:**
```bash
docker run -p 8000:8000 person-tracker
```

The stream will be available at: `http://localhost:8000/video`.

---

## Configuration

- **YOLO detection threshold:** change `conf` in `generate_frames()`.  
- **Tracked class:** currently only `person` (class 0) is tracked.  
- **DeepSort:** `max_age` controls how long a track remains active without updates.

---


---

*This README is formatted in Markdown (`README.md`) for GitHub display.*

