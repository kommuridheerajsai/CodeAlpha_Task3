# CodeAlpha_Task 3_Object_Detection_and_Tracking

##  Project Title

Object Detection and Tracking using YOLO and OpenCV

##  Project Description

This project is developed as part of the **CodeAlpha Artificial Intelligence Internship**.

The main objective of this project is to detect and track objects in real time using a webcam or video file. The system uses a pre-trained YOLO model for object detection and OpenCV for video processing. It detects objects in each frame, draws bounding boxes, displays class labels, and assigns tracking IDs to moving objects.

##  Objectives

* Capture real-time video using webcam or video file.
* Use a pre-trained YOLO model for object detection.
* Detect multiple objects in video frames.
* Draw bounding boxes around detected objects.
* Display object labels and tracking IDs.
* Show the output in real time.

##  Technologies Used

* Python
* OpenCV
* YOLOv8
* Ultralytics
* Computer Vision

##  Libraries Used

```bash
opencv-python
ultralytics
```

##  Installation

###  Install Required Libraries

```bash
python -m pip install ultralytics opencv-python
```

##  How to Run

Run the Python file using:

```bash
python object_detection_tracking.py
```

To stop the program, press:

```bash
q
```

##  Working Process

1. The webcam or video file is opened using OpenCV.
2. The video is processed frame by frame.
3. Each frame is passed to the YOLO model.
4. YOLO detects objects present in the frame.
5. Bounding boxes are drawn around detected objects.
6. Labels and tracking IDs are displayed.
7. The final output is shown in real time.

##  Project Flow

```text
Webcam / Video Input
        ↓
Read Frame using OpenCV
        ↓
YOLO Object Detection
        ↓
Object Tracking
        ↓
Bounding Boxes + Labels + Tracking IDs
        ↓
Real-Time Output Display
```

##  Features

* Real-time object detection.
* Supports webcam input.
* Supports video file input.
* Detects multiple objects.
* Displays bounding boxes.
* Shows object labels.
* Tracks objects with IDs.

##  Example Detected Objects

The model can detect common objects such as:

* Person
* Car
* Chair
* Bottle
* Laptop
* Mobile phone
* Dog
* Cat
* Bus
* Bicycle

##  Output

The output window displays detected objects with bounding boxes, labels, confidence scores, and tracking IDs.

##  Future Improvements

* Add object counting feature.
* Save output video.
* Add Streamlit web interface.
* Improve tracking using Deep SORT.
* Add alert system for specific objects.

##  Conclusion

This project successfully demonstrates real-time object detection and tracking using YOLO and OpenCV. It helps understand the basics of computer vision, object detection, video processing, and AI-based tracking systems.

##  Screenshot
```
object detection.png
```
##  Author

**Dheeraj Sai Kommuri**

##  Internship

**CodeAlpha Artificial Intelligence Internship**
