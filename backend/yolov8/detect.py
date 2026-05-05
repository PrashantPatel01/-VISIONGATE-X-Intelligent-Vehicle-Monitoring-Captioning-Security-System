from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

def detect_objects(video_path):
    results_list = []
    cap = cv2.VideoCapture(video_path)
    while True:
        ret, frame = cap.read()
        if not ret: break
        detections = model.predict(frame)
        for det in detections[0].boxes.data.tolist():
            x1, y1, x2, y2, conf, cls = det
            class_name = model.model.names[int(cls)]
            if class_name in ["car", "motorcycle"]:
                # Simplified demo logic
                results_list.append({
                    "type": class_name,
                    "helmet": "Yes" if class_name == "car" else "No",  # placeholder
                    "plate_region": frame[int(y1):int(y2), int(x1):int(x2)]
                })
    cap.release()
    return results_list
