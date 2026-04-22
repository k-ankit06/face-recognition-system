import cv2
import os
import numpy as np
face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')


actors_name= ['Angelina Jolie', 'Brad Pitt', 'Jennifer Lawrence', 'Johnny Depp', 'Megan Fox', 'Robert Downey Jr', 'Sandra Bullock', 'Tom Cruise', 'Tom Hanks', 'Will Smith']

path = r"d:\face recognisation system\images"

labels =  []
actor_faces = []

for actors in actors_name:
   actor_folder = os.path.join(path,actors)
   actor_index = actors_name.index(actors)

   for images in os.listdir(actor_folder):
      print(images)
      actor_img_path = os.path.join(actor_folder, images)
      array_img = cv2.imread(actor_img_path)
      gray_img = cv2.cvtColor(array_img, cv2.COLOR_BGR2GRAY)

      face_roi = face_detector.detectMultiScale(gray_img, 1.2, 3)
      
      for x, y, w, h in face_roi:
       crop_face = gray_img[y:y+h, x:x+w]  
      labels.append(actor_index)
      actor_faces.append(crop_face)
 
labels_array = np.array(labels)
actor_faces_array = np.array(actor_faces, dtype= 'object')


# model ----->   Algo

model = cv2.face.LBPHFaceRecognizer_create()

model.train(actor_faces_array, labels_array)

model.save("face_recognization_system.yml")


  