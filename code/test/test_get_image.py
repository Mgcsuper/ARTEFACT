import cv2
from teamd.code.src.Traitement_image_manuel import ident_image, centrageBalise

import numpy as np

cap = cv2.VideoCapture(1)
tmp = None  # 

while True: 
    succes, img = cap.read()
    img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    markerIds, markerCorners, tvecs = ident_image(img_g)

    if markerIds != None:
        tmp = markerIds 
        mx, my = centrageBalise(markerCorners[0][0], np.shape(img_g)) # mx vertical, my horizontal

    cv2.imshow('Img',img_g)

    if cv2.waitKey(5) == ord('q'):
        break
  

# Release and destroy all windows before termination
cap.release()

cv2.destroyAllWindows()
