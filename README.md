# Object Detection Model

This repository contains the object detection model for helipad and target identification, developed as part of the AeroTHON 2025 competition conducted by SAE India. This is a standalone ML model repository separated from the main drone project for easier understanding and testing.

## About AeroTHON

This model was created for the AeroTHON Drone Project 2025, a competition organized by SAE India. The complete drone software system can be found in the main repository:

https://github.com/rangabharathkumar/AeroTHON_Drone_project_2k25

The main repository contains all the drone control software, hardware integration, and mission planning systems. This repository focuses specifically on the object detection machine learning model for identifying landing zones and target areas.

## Project Overview

The object detection model is designed to identify helipads, landing zones, and target areas from aerial drone footage. The model uses YOLOv8 architecture to perform real-time object detection, enabling the drone to locate safe landing zones and coordinate payload delivery with precision.

## Model Architecture

This project uses YOLOv8n-OIV7, a pre-trained YOLO model optimized for object detection tasks:

- **Architecture**: YOLOv8n (nano variant)
- **Training Dataset**: Open Images V7
- **Framework**: Ultralytics YOLO
- **Model Format**: PyTorch (.pt)
- **Use Case**: Real-time helipad and target detection for autonomous landing and payload delivery

## Repository Contents

- `object_detection.py` - Main inference script for video processing with YOLOv8
- `yolov8n-oiv7.pt` - Pre-trained YOLOv8 model weights
- `Drone footage reveals scale of flooding across Europe.mp4` - Sample input video for testing
- `output_video.avi` - Processed output video with detection annotations

## Model Features

- Real-time object detection on video streams
- Bounding box visualization with confidence scores
- Optimized for edge device deployment (Raspberry Pi)
- Low latency inference suitable for drone applications
- Support for multiple object classes
- Frame-by-frame processing with annotation overlay

## Requirements

```
opencv-python
ultralytics
torch
numpy
```

## Installation

Install the required dependencies:

```bash
pip install opencv-python ultralytics torch numpy
```

## Usage

### Running Object Detection on Video

To run object detection on a video file:

```python
python object_detection.py
```

Make sure to update the following paths in the script:
- `model` path: Location of your YOLOv8 model file
- `video_path`: Path to your input video
- `output_path`: Desired location for the output video

### Using the Model in Your Code

```python
from ultralytics import YOLO
import cv2

# Load the model
model = YOLO("yolov8n-oiv7.pt")

# Run inference on an image or video frame
results = model(frame)

# Get annotated frame
annotated_frame = results[0].plot()
```

## Testing

A sample drone footage video is included in the repository for testing purposes. The model processes the video frame by frame and outputs an annotated video showing detected objects with bounding boxes and confidence scores.

## Integration with Drone System

This model is integrated with the main drone system for:

- **Precision Landing**: Identifying safe landing zones and helipads
- **Target Acquisition**: Locating specific targets for payload delivery
- **Navigation Assistance**: Detecting landmarks and reference points
- **Mission Coordination**: Real-time object tracking during autonomous flights

The model outputs are used by the drone's flight controller to make navigation decisions and execute landing or payload drop maneuvers.

For complete system integration and deployment instructions, refer to the main drone project repository.

## Performance

The YOLOv8n model provides:
- Fast inference speed suitable for real-time applications
- Good accuracy for object detection tasks
- Low computational requirements for edge devices
- Efficient processing of high-resolution drone footage

## Related Repositories

This is one of three ML models used in the AeroTHON drone project:

1. **Disaster Detection Model**
   - https://github.com/rangabharathkumar/Disaster_detection_model.git

2. **Helipad/Target Detection Model** (this repository)
   - https://github.com/rangabharathkumar/Object_Detection_model.git

3. **Payload Drop Point Detection Model**
   - https://github.com/rangabharathkumar/Payload_Drop_Point_Detection_Model.git

## Notes

- This repository contains only the ML model and test code
- For complete drone system functionality, hardware integration is required
- The model is optimized for deployment on Raspberry Pi and similar edge devices
- Output video format is AVI with XVID codec
- Press 'q' during video playback to stop processing early

## Author

Rangabharath Kumar

## Competition

AeroTHON 2025 - SAE India

## License

This project was developed for the AeroTHON competition organized by SAE India.
