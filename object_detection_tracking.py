import cv2
from ultralytics import YOLO

# Load pre-trained YOLOv8 model
model = YOLO("yolov8n.pt")  # n = nano version, fast and lightweight

# Open webcam
cap = cv2.VideoCapture(0)

# If you want to use video file, replace above line with:
# cap = cv2.VideoCapture("video.mp4")

if not cap.isOpened():
    print("Error: Could not open webcam or video file.")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        print("Video ended or frame not received.")
        break

    # Object detection + tracking
    results = model.track(frame, persist=True)

    # Draw bounding boxes, labels, and tracking IDs
    annotated_frame = results[0].plot()

    # Display output
    cv2.imshow("Object Detection and Tracking", annotated_frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release camera and close window
cap.release()
cv2.destroyAllWindows()