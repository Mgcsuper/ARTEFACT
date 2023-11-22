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


mode_auto = False

def lancer_mode_auto ():
    #cap = cv2.VideoCapture(0)
    global mode_auto
    mode_auto = True
    cpt=0
    while mode_auto: 
        # succes, img = cap.read()

        # markerIds, markerCorners, tvecs = ident_image(img)

        # cv2.imshow('Img',img)
        time.sleep(1)
        # if cv2.waitKey(5) == ord('q'):
        #     break
        cpt+=1
        print("bonjour",cpt)
    
    # Release and destroy all windows before termination
    # cap.release()

    # cv2.destroyAllWindows()

def sortir_mode_auto():
    global mode_auto
    mode_auto = False
