Face Detection and Recognition

A Python-based AI application developed as part of the CodSoft Internship – Task 3. The project detects faces in real-time using a webcam and identifies faces in images using OpenCV's Haar Cascade classifier. It also includes an experimental face-recognition module.

Features
Real-time webcam face detection
Face detection in images
Number of detected faces
Bounding boxes around detected faces
Experimental face recognition
Simple command-line menu
Pre-trained Haar Cascade face detection model
Technologies Used
Python
OpenCV
NumPy
Haar Cascade Classifier
Project Structure
Codsoft_Task3_FaceDetection/
│
├── app.py
├── image_detection.py
├── face_recognition.py
├── main.py
├── requirements.txt
├── README.md
└── known_faces/
Installation

Create and activate a virtual environment:

python -m venv .venv
.\.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt
Run the Application

Start the main menu:

python main.py

Choose an option:

1. Webcam Face Detection
2. Image Face Detection
3. Face Recognition
4. Exit
Face Recognition

Place reference images inside:

known_faces/

Example:

known_faces/
└── Yashwanth.jpg

The recognition module compares the detected webcam face with the reference images.

Note: The recognition component is a lightweight demonstration. The primary detection functionality uses OpenCV's Haar Cascade classifier.

Internship Task

Organization: CodSoft
Task: Task 3 – Face Detection and Recognition
Domain: Artificial Intelligence / Computer Vision

Future Improvements
Deep-learning-based face detection
ArcFace-based recognition
Better recognition accuracy
Confidence scores
Video file processing
Graphical user interface
Face database management