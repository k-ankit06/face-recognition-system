import cv2
import os
import numpy as np
face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

loading_model = cv2.face.LBPHFaceRecognizer_create()
loading_model.read(r"d:\face recognisation system\face_recognization_system.yml")

actors_name= ['Angelina Jolie', 'Brad Pitt', 'Jennifer Lawrence', 'Johnny Depp', 'Megan Fox', 'Robert Downey Jr', 'Sandra Bullock', 'Tom Cruise', 'Tom Hanks', 'Will Smith']

cap = cv2.VideoCapture(0)

while True:
    isTrure, frame = cap.read()
    GeneratorExit
    gray_face = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    
    face_roi = face_detector.detectMultiScale(gray_face, 1.3, 3)

    for x, y, w, h in face_roi:
       cv2.rectangle(frame, (x, y), (x+w, y+h), (20,244,45), 3)

       face_Crop = gray_face[y:y+h, x:x+w]

       label, confidence =loading_model.predict(face_Crop)

       cv2.putText(frame, f"{actors_name[label]}, confidence: {confidence}", (x-15, y-15), cv2.FONT_HERSHEY_PLAIN, 2, (20,240, 34),3)


    cv2.imshow("Face Recognization System", frame)
   
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break