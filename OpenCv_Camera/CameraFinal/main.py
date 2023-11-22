import cv2 
import glob 
from cv2 import aruco

if __name__ == "__main__":
    from ManipCam import ident_image
    from ManipCam import afficher_contour
else :
    from OpenCv_Camera.CameraFinal.ManipCam import ident_image
    from OpenCv_Camera.CameraFinal.ManipCam import afficher_contour

import numpy as np

cap = cv2.VideoCapture(0)


while True: 
    succes, img = cap.read()

    markerIds, markerCorners, tvecs = ident_image(img)

    cv2.imshow('Img',img)

    if cv2.waitKey(5) == ord('q'):
        break
  

# Release and destroy all windows before termination
cap.release()

cv2.destroyAllWindows()

