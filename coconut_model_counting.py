from ultralytics import YOLO
import cv2
import os

# Load model
model = YOLO("yolov8n.pt")

# Input video
cap = cv2.VideoCapture("video.mp4")

# Get video properties
width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps    = int(cap.get(cv2.CAP_PROP_FPS))

# 📁 Save path (Desktop)
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop", "output.mp4")

# Video writer
out = cv2.VideoWriter(
    desktop_path,
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (width, height)
)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Person detection only
    results = model(frame, classes=0)

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Draw box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, "Person", (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Write frame to output video
    out.write(frame)

cap.release()
out.release()
cv2.destroyAllWindows()

print(f"✅ Video saved on Desktop: {desktop_path}")