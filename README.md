# Face Liveness Detection System

A real-time **Face Liveness Detection System** built to prevent spoofing attacks caused by photos, videos, or screen replays. The system verifies whether a real human is present by analyzing facial movements such as eye blinking and motion patterns.

This project was **nominated for the Smart India Hackathon**, recognizing its potential for real-world security applications.

---

## 🚀 Features

- Real-time face detection using OpenCV  
- Eye blink detection for liveness verification  
- Motion-based anti-spoofing checks  
- Works with live webcam feed  
- Lightweight and efficient for real-time use  

---

## 🛠️ Tech Stack

- **Programming Language:** Python  
- **Computer Vision:** OpenCV  
- **Machine Learning:** Facial landmark detection  
- **Data Processing:** NumPy  
- **Hardware:** Webcam  

---

## 🧠 How It Works

1. Captures live video feed from the webcam  
2. Detects facial landmarks  
3. Monitors eye aspect ratio (EAR) to detect blinking  
4. Analyzes facial motion to confirm live presence  
5. Flags spoof attempts using static images or videos  

---

## 📌 Use Cases

- Online examination proctoring  
- KYC and identity verification  
- Secure login systems  
- Biometric authentication platforms  

---

## 🏆 Achievements

- **Nominated for Smart India Hackathon**
- Designed for scalability and real-world deployment  

---

## 📂 Project Setup

```bash
git clone https://github.com/your-username/face-liveness-detection.git
cd face-liveness-detection
pip install -r requirements.txt
python main.py
