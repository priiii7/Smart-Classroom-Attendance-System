# Smart Classroom Attendance and Emotion Analytics System

An AI-powered classroom monitoring system that automates attendance tracking and analyzes student emotions and engagement in real time using Computer Vision and Machine Learning.

## Project Overview

The Smart Classroom Attendance and Emotion Analytics System is designed to enhance classroom management by combining:

- Automated Face Recognition Attendance
- Real-Time Emotion Detection
- Student Engagement Analysis
- Interactive Analytics Dashboard

The system identifies students through facial recognition, records attendance automatically, detects emotions during class sessions, and provides insights through a dashboard.

##  Features

### Automated Attendance System
- Face recognition-based attendance
- Eliminates manual attendance process
- Stores attendance records automatically

### Emotion Detection
- Detects emotions such as:
  - Happy
  - Neutral
  - Sad
  - Angry
  - Fear
  - Surprise

###  Engagement Analytics
- Calculates engagement based on emotional responses
- Generates insights for classroom analysis

### Dashboard Visualization
- Attendance reports
- Emotion trends
- Student engagement metrics
- Interactive visualizations

---

## Technologies Used

### Programming Language
- Python

### Libraries & Frameworks
- OpenCV
- DeepFace
- RetinaFace
- NumPy
- Pandas
- Streamlit

### Machine Learning & Computer Vision
- Face Detection
- Face Recognition
- Emotion Classification

---

## Project Structure

```text
Smart-Classroom-Attendance-System/
│
├── attendance/
│   ├── attendance.py
│   └── student_images/
│
├── emotion/
│   ├── __init__.py
│   └── emotion.py
│
├── attention/
│   └── attention.py
│
├── reports/
│   └── engagement.py
│
├── dashboard/
│   └── app.py
│
├── esp32_stream/
│   └── receiver.py
│
├── main.py
├── attendance.csv
├── emotion_log.csv
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/SaniyaRaj/Smart-Classroom-Attendance-System.git
cd Smart-Classroom-Attendance-System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run the main application:

```bash
python main.py
```

Run Streamlit dashboard:

```bash
streamlit run dashboard/app.py
```

---

## Outputs

- Automatic attendance logging
- Emotion detection reports
- Student engagement scores
- Dashboard visualizations

---

## Applications

- Smart Classrooms
- Educational Analytics
- Student Engagement Monitoring
- Automated Attendance Management
- Learning Behavior Analysis

---

## Future Enhancements

- Cloud Database Integration
- Real-Time Teacher Alerts
- Attendance Analytics Dashboard
- Mobile Application Support
- Multi-Classroom Monitoring
- AI-Based Performance Prediction

---

## Team Members

**Saniya Raj**

B.Tech – Electronics and Communication Engineering with specialization in Data Science

SRM Institute of Science and Technology

GitHub: https://github.com/SaniyaRaj

**Aditri Rathore**

B.Tech – Electronics and Communication Engineering with specialization in Data Science

SRM Institute of Science and Technology

https://github.com/Aditri-R

**Priya Kumari**

B.Tech – Electronics and Communication Engineering with specialization in Data Science

SRM Institute of Science and Technology

---

## Acknowledgement

This project was developed as part of an academic initiative to explore the applications of Artificial Intelligence, Computer Vision, and Data Analytics in Smart Education Systems.
