import streamlit as st
import cv2
import numpy as np
import math
from ultralytics import YOLO
from PIL import Image

# Load the YOLO model
model = YOLO("Models/best.pt")

# Class names
classNames = ["fake", "real"]

def check_lighting(frame, threshold=30):
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray_frame)  # Calculate average brightness
    return brightness > threshold

def detect_objects(frame):
    results = model(frame)
    return results

def process_frame(frame):
    if check_lighting(frame):
        results = detect_objects(frame)
        for r in results:
            boxes = r.boxes
            for box in boxes:
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                w, h = x2 - x1, y2 - y1
                conf = math.ceil((box.conf[0] * 100)) / 100
                cls = int(box.cls[0])
                color = (0, 255, 0) if classNames[cls] == 'real' else (0, 0, 255)
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(frame, f'{classNames[cls].upper()} {int(conf*100)}%',
                            (max(0, x1), max(35, y1)), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2, cv2.LINE_AA)
    else:
        cv2.putText(frame, "Insufficient Lighting - Please Adjust", (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
    return frame

def main():
    st.title("Real-Time Object Detection with YOLOv8")
    
    # File uploader
    uploaded_file = st.file_uploader("Choose a video file", type=['mp4', 'avi', 'mov'])
    
    if uploaded_file is not None:
        cap = cv2.VideoCapture(uploaded_file.name)
        stframe = st.empty()

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                st.write("Video stream ended")
                break
            
            frame = process_frame(frame)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # Convert to RGB
            stframe.image(frame, channels="RGB", use_column_width=True)

        cap.release()

if __name__ == "__main__":
    main()
