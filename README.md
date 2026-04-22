# 🔍 Face Recognition System

Real-time AI-powered face recognition system that works on both **desktop** and **mobile** browsers.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-SocketIO-green?logo=flask)
![OpenCV](https://img.shields.io/badge/OpenCV-Face_Recognition-red?logo=opencv)

## ✨ Features

- 🎯 **Real-time face detection & recognition** using LBPH algorithm
- 🌐 **Web-based** — works on any browser (desktop + mobile)
- 📱 **Mobile responsive** — fullscreen, front/back camera switch
- 🔒 **HTTPS support** via Cloudflare tunnel for live deployment
- 🎨 **Premium dark UI** with glassmorphism, scan animations, and glow effects
- ⚡ **WebSocket-based** communication for low-latency processing
- 📊 **Live stats** — FPS counter, processing time, confidence bars

## 🚀 Setup & Run

### 1. Install Dependencies
```bash
pip install flask flask-socketio opencv-contrib-python numpy
```

### 2. Train the Model
Place actor images in the `images/` folder (one subfolder per actor), then run:
```bash
python train_face_recognization.py
```

### 3. Run Locally
```bash
python app.py
```
Open `http://localhost:5000` in your browser.

### 4. Go Live (Public Access)
Download [cloudflared](https://github.com/cloudflare/cloudflared/releases) and run:
```bash
cloudflared tunnel --url http://localhost:5000
```
Share the generated `https://....trycloudflare.com` URL with anyone!

## 📂 Project Structure

```
face-recognition-system/
├── app.py                          # Flask + SocketIO backend
├── templates/
│   └── index.html                  # Responsive web UI
├── train_face_recognization.py     # Model training script
├── frontend_face_rrecognization.py # Original OpenCV desktop version
├── face_recognization_system.yml   # Trained LBPH model
├── images/                         # Training images
│   ├── Angelina Jolie/
│   ├── Brad Pitt/
│   ├── Jennifer Lawrence/
│   ├── Johnny Depp/
│   ├── Megan Fox/
│   ├── Robert Downey Jr/
│   ├── Sandra Bullock/
│   ├── Tom Cruise/
│   ├── Tom Hanks/
│   └── Will Smith/
├── .gitignore
└── README.md
```

## 🛠️ Tech Stack

- **Backend**: Python, Flask, Flask-SocketIO
- **AI/ML**: OpenCV (Haar Cascade + LBPH Face Recognizer)
- **Frontend**: HTML5, CSS3, JavaScript, Socket.IO
- **Deployment**: Cloudflare Tunnel

## 👤 Actors Recognized

| # | Actor |
|---|-------|
| 1 | Angelina Jolie |
| 2 | Brad Pitt |
| 3 | Jennifer Lawrence |
| 4 | Johnny Depp |
| 5 | Megan Fox |
| 6 | Robert Downey Jr |
| 7 | Sandra Bullock |
| 8 | Tom Cruise |
| 9 | Tom Hanks |
| 10 | Will Smith |

## 📝 License

This project is for educational purposes.
