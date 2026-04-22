from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import cv2
import numpy as np
import base64

app = Flask(__name__)
app.config['SECRET_KEY'] = 'face-recognition-secret'
socketio = SocketIO(app, cors_allowed_origins="*", max_http_buffer_size=10 * 1024 * 1024)

# Load face detection and recognition models
face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

loading_model = cv2.face.LBPHFaceRecognizer_create()
loading_model.read(r"d:\face recognisation system\face_recognization_system.yml")

actors_name = [
    'Angelina Jolie', 'Brad Pitt', 'Jennifer Lawrence', 'Johnny Depp',
    'Megan Fox', 'Robert Downey Jr', 'Sandra Bullock', 'Tom Cruise',
    'Tom Hanks', 'Will Smith'
]


@app.route('/')
def index():
    return render_template('index.html')


@socketio.on('connect')
def handle_connect():
    print('Client connected')


@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')


@socketio.on('frame')
def handle_frame(data):
    try:
        # Decode base64 image from browser
        if ',' in data:
            data = data.split(',')[1]

        img_data = base64.b64decode(data)
        nparr = np.frombuffer(img_data, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if frame is None:
            emit('results', [])
            return

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(gray, 1.3, 3)

        results = []
        for (x, y, w, h) in faces:
            face_crop = gray[y:y+h, x:x+w]
            try:
                label, confidence = loading_model.predict(face_crop)
                results.append({
                    'x': int(x),
                    'y': int(y),
                    'w': int(w),
                    'h': int(h),
                    'name': actors_name[label],
                    'confidence': round(float(confidence), 2)
                })
            except Exception:
                results.append({
                    'x': int(x),
                    'y': int(y),
                    'w': int(w),
                    'h': int(h),
                    'name': 'Unknown',
                    'confidence': 0
                })

        emit('results', results)
    except Exception as e:
        print(f'Error processing frame: {e}')
        emit('results', [])


if __name__ == '__main__':
    PORT = 5000
    print("\n" + "="*60)
    print("  Face Recognition System - Web App")
    print("="*60)
    print(f"  Local:   http://localhost:{PORT}")
    print(f"  Network: http://0.0.0.0:{PORT}")
    print("="*60 + "\n")
    socketio.run(app, host='0.0.0.0', port=PORT, debug=False, allow_unsafe_werkzeug=True)
