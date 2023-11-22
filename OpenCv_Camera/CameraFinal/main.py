import cv2 
import glob 
import time


if __name__ == "__main__":
    from ManipCam import ident_image
    from ManipCam import afficher_contour
else :
    from OpenCv_Camera.CameraFinal.ManipCam import ident_image
    from OpenCv_Camera.CameraFinal.ManipCam import afficher_contour


import numpy as np


def lancer_mode_auto ():
    #cap = cv2.VideoCapture(0)
    while True: 
        # succes, img = cap.read()

        # markerIds, markerCorners, tvecs = ident_image(img)

        # cv2.imshow('Img',img)
        time.sleep(5)
        # if cv2.waitKey(5) == ord('q'):
        #     break
        print("bonjour")
    
    # Release and destroy all windows before termination
    # cap.release()

    # cv2.destroyAllWindows()

