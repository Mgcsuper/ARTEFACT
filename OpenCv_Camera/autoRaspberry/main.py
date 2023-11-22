import cv2 
import glob 
from cv2 import aruco

if __name__ == "__main__":
    from ManipCam import ident_image
    from ManipCam import afficher_contour
    """
    import sys 
    sys.path.append("../../Moteur")
    import bibMoteur as Engine
    """
    
else :
    from OpenCv_Camera.CameraFinal.ManipCam import ident_image
    from OpenCv_Camera.CameraFinal.ManipCam import afficher_contour
    import Moteur.bibMoteur as Engine

import numpy as np

def strategie1(M):
    forward = 0
    turn = 0
    speed = 50
    while True: 
        succes, img = cap.read()

        markerIds, markerCorners, tvecs = ident_image(img)

        #M.run(forward,turn)

        if cv2.waitKey(5) == ord('q'):
            break


def strategie2(M):
    while True: 
        succes, img = cap.read()

        markerIds, markerCorners, tvecs = ident_image(img)
        if markerIds is None:
            print('tourner')
            #M.tourner(1,0.1)
        else:
            print('avancer')
            #M.avancer(50,0.1)

        if cv2.waitKey(5) == ord('q'):
            break

        cv2.imshow("tt",img)

#Moteur = Engine.MotorDriver()
cap = cv2.VideoCapture(1)

strategie2(None)

# if __name__ == "__main__":
#     pass
# else:
#     Moteur = Engine.MotorDriver()
#     strategie2(Moteur)
    


# Release and destroy all windows before termination
cap.release()

cv2.destroyAllWindows()

