import cv2
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

app = FastAPI()

model = YOLO("yolov8n.pt")

tracker = DeepSort(max_age=30)

stream_url = "https://video2archives.earthcam.com/earthcamtv-vod/_definst_/mp4:archives/9106/backup.mp4/playlist.m3u8"
cap = cv2.VideoCapture(stream_url)


def generate_frames():
    while True:
        ret, frame = cap.read()
        if not ret:
            break


        results = model.predict(frame, conf=0.3, verbose=False)[0]

        detections = []
        for box, cls, conf in zip(results.boxes.xyxy, results.boxes.cls, results.boxes.conf):
            if int(cls) == 0 and conf > 0.3:  # класс "person"
                x1, y1, x2, y2 = map(int, box)
                detections.append(([x1, y1, x2 - x1, y2 - y1], conf, "person"))


        tracks = tracker.update_tracks(detections, frame=frame)


        for track in tracks:
            if not track.is_confirmed():
                continue
            track_id = track.track_id
            l, t, w, h = map(int, track.to_tlwh())
            cv2.rectangle(frame, (l, t), (l + w, t + h), (0, 255, 0), 2)
            cv2.putText(frame, f"ID {track_id}", (l, t - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)


        ret, buffer = cv2.imencode(".jpg", frame)
        frame_bytes = buffer.tobytes()


        yield (b"--frame\r\n"
               b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n")


@app.get("/video")
def video_feed():
    return StreamingResponse(generate_frames(),
                             media_type="multipart/x-mixed-replace; boundary=frame")
