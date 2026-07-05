# 🚗 AI-Based Driver Drowsiness Detection System

A real-time Driver Drowsiness Detection System built using **Python**, **OpenCV**, **MediaPipe**, and **Dlib**. The application continuously monitors the driver's facial features through a webcam and detects signs of fatigue such as prolonged eye closure, yawning, and abnormal head posture. When drowsiness is detected, the system triggers real-time audio and visual alerts to improve driver safety.

---

## 📌 Project Overview

Driver fatigue is one of the major causes of road accidents worldwide. This project leverages Computer Vision and Artificial Intelligence to continuously monitor a driver's facial landmarks and identify fatigue indicators in real time.

The system computes:

- Eye Aspect Ratio (EAR)
- Mouth Aspect Ratio (MAR)
- Head Pose Estimation

When predefined thresholds are exceeded, the system immediately generates alerts to notify the driver.

---

## 🚀 Features

- ✅ Real-time webcam monitoring
- ✅ Eye Aspect Ratio (EAR) based eye closure detection
- ✅ Mouth Aspect Ratio (MAR) based yawn detection
- ✅ Head pose estimation
- ✅ Facial landmark detection using Dlib
- ✅ Audio alert system
- ✅ Visual warning notifications
- ✅ Fast and lightweight implementation
- ✅ Modular project architecture

---

# 🛠️ Technology Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Face Landmark Detection | Dlib |
| Face Mesh | MediaPipe |
| Image Processing | NumPy |
| Frontend | HTML, CSS, JavaScript |
| Backend | FastAPI / Flask *(depending on your implementation)* |

---

# 📂 Project Structure

```text
AI-Based-Driver-Drowsiness-Detection/
│
├── detector.py
├── EAR.py
├── MAR.py
├── HeadPose.py
├── main.py
│
├── static/
├── templates/
│
├── dlib_shape_predictor/
│   └── shape_predictor_68_face_landmarks.dat
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# ⚙️ How It Works

1. Capture live webcam video.
2. Detect the driver's face.
3. Extract facial landmarks.
4. Calculate Eye Aspect Ratio (EAR).
5. Calculate Mouth Aspect Ratio (MAR).
6. Estimate head pose.
7. Detect fatigue indicators.
8. Trigger visual and audio alerts.
9. Continue real-time monitoring.

---

# 👁️ Drowsiness Indicators

### Eye Aspect Ratio (EAR)

Detects prolonged eye closure, one of the strongest indicators of fatigue.

### Mouth Aspect Ratio (MAR)

Detects yawning by measuring mouth opening.

### Head Pose Estimation

Tracks abnormal head movement and driver attention.

---

# 📥 Installation

Clone the repository

```bash
git clone https://github.com/SammetaSriHarshithanjali/AI-Based-Driver-Drowsiness-Detection.git
```

Navigate to the project folder

```bash
cd AI-Based-Driver-Drowsiness-Detection
```

Install the required packages

```bash
pip install -r requirements.txt
```

---

# 📦 Download Required Dlib Model

The pretrained Dlib facial landmark model is **not included** in this repository because GitHub limits browser uploads to 25 MB.

Download it from the official Dlib models repository:

https://github.com/davisking/dlib-models/raw/master/shape_predictor_68_face_landmarks.dat.bz2

### Steps

1. Download the file.
2. Extract the `.bz2` archive.
3. Place the extracted file:

```
shape_predictor_68_face_landmarks.dat
```

inside:

```
dlib_shape_predictor/
```

Your folder should look like:

```text
dlib_shape_predictor/
└── shape_predictor_68_face_landmarks.dat
```

---

# ▶️ Run the Project

```bash
python main.py
```

---

# 📊 Results

- Real-time driver monitoring
- Accurate eye blink detection
- Reliable yawn detection
- Real-time fatigue alerts
- Low processing latency
- Efficient CPU performance

---

# 💡 Future Improvements

- Mobile application support
- Night vision enhancement
- Driver distraction detection
- Emotion recognition integration
- Cloud dashboard
- Deep Learning-based fatigue detection
- Docker deployment

---

# 📚 Skills Demonstrated

- Python
- OpenCV
- Dlib
- MediaPipe
- Computer Vision
- Image Processing
- Facial Landmark Detection
- Real-Time Video Processing
- Human Pose Analysis
- AI-based Safety Systems

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push your branch
5. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👩‍💻 Author

**Anjali**

**Machine Learning | Deep Learning | Computer Vision | Data Engineering**

If you found this project helpful, please consider giving it a ⭐ on GitHub.