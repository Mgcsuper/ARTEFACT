import cv2 
import glob 
from cv2 import aruco

if __name__ == "__main__":
    from ManipCam import ident_image
    from ManipCam import afficher_contour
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
    
    


def strategie2(M, ca):
    cap = cv2.VideoCapture(0)
    
    while True: 
        succes, img = ca.read()

        print(img)
        if img != None:
            markerIds, markerCorners, tvecs = ident_image(img)

            if markerIds is None:
                print('tourner')
                #M.tourner(1,0.1)
            else:
                print('avancer')
                #M.avancer(50,0.1)

            if cv2.waitKey(5) == ord('q'):
                break

            # cv2.imshow("tt",img)

    cap.release()
    
    # Release and destroy all windows before termination
    # cv2.destroyAllWindows()

if __name__ == "__main__":
    Moteur = Engine.MotorDriver()
    strategie2(Moteur)

    

    

