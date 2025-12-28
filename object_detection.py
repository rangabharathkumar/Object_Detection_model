import cv2
from ultralytics import YOLO

# Load the trained YOLOv8 model
model = YOLO("D:/rudra/New folder/final/object_detection/yolov8n-oiv7.pt")  # Replace with the path to your .pt file

# Load the input video
video_path = "D:/rudra/New folder/final/object_detection/Drone footage reveals scale of flooding across Europe.mp4"  # Replace with your video path
cap = cv2.VideoCapture(video_path)

# Output video settings
output_path = "output_video.avi"
fourcc = cv2.VideoWriter_fourcc(*'XVID')
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLOv8 inference on the frame
    results = model(frame)

    # Visualize the results on the frame
    annotated_frame = results[0].plot()

    # Write the frame to the output video
    out.write(annotated_frame)

    # Show the frame (optional)
    cv2.imshow('YOLOv8 Detection', annotated_frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release everything
cap.release()
out.release()
cv2.destroyAllWindows()
