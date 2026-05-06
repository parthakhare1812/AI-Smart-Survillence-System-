AI Smart Surveillance System
📌 Overview

AI Smart Surveillance System is an advanced real-time monitoring platform built using Python, OpenCV, Flask, and YOLOv8.
The system performs intelligent surveillance through:

Real-time person detection
People counting
Crowd detection
Intrusion detection
Motion-based anomaly detection
Suspicious activity alerts
Automatic alert image saving

This project simulates a modern AI-powered security monitoring system similar to those used in smart cities, offices, airports, and surveillance centers.

🚀 Features
✅ Real-Time Person Detection

Uses YOLOv8 for accurate human detection from live webcam feed.

✅ People Counting

Counts total detected persons in real time.

✅ Crowd Detection

Triggers alerts when crowd size exceeds a threshold.

✅ Intrusion Detection

Detects when a person enters a restricted zone.

✅ Suspicious Activity Detection

Uses motion analysis and frame differencing to detect unusual movement.

✅ Auto Alert Snapshot Saving

Automatically stores suspicious frames inside the alerts folder.

✅ Live Flask Dashboard

Streams the surveillance feed in a browser using Flask.

🛠️ Tech Stack
Technology	Purpose
Python	Backend Logic
Flask	Web Application
OpenCV	Computer Vision
YOLOv8	Object Detection
NumPy	Frame Processing
📂 Project Structure
ai-smart-surveillance/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── alerts/
│   └── css/
│       └── style.css
│
└── yolov8n.pt
⚙️ Installation
1️⃣ Clone Repository
git clone https://github.com/yourusername/ai-smart-surveillance.git
2️⃣ Move Into Project Folder
cd ai-smart-surveillance
3️⃣ Install Dependencies
pip install -r requirements.txt
📦 requirements.txt
flask
opencv-python
ultralytics
numpy
▶️ Running the Project

Run the Flask server:

python app.py
🌐 Open Browser
http://127.0.0.1:5000
🧠 How It Works
YOLOv8 Person Detection

The system uses the YOLOv8 nano model (yolov8n.pt) to detect humans from webcam frames.

Crowd Detection

If the number of detected people exceeds the threshold, a crowd alert is displayed.

Intrusion Detection

A restricted zone is defined on the frame.
If a person enters that area, an intrusion alert is triggered.

Anomaly Detection

The system compares consecutive frames to identify sudden movement or suspicious activity using:

Frame differencing
Thresholding
Contour detection
Alert Saving

Whenever suspicious movement or intrusion is detected:

A screenshot is automatically saved in:
static/alerts/
📸 Output Features

The live dashboard displays:

🟢 Person Detection Boxes
🟡 People Counter
🔴 Intrusion Alerts
🚨 Suspicious Activity Warnings
👥 Crowd Detection Notifications
🔥 Future Enhancements
Planned Features
Face Recognition
Fire & Smoke Detection
Weapon Detection
Email Alert System
Cloud Database Integration
Multi-Camera Support
AI Heatmaps
Night Vision Support
💡 Use Cases
Smart City Surveillance
Office Security Systems
College Campus Monitoring
Intrusion Detection Systems
Industrial Safety Monitoring
Smart Traffic Surveillance