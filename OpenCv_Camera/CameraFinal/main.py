import cv2 
import glob 
import time
import threading


if __name__ == "__main__":
    from ManipCam import ident_image
    from ManipCam import afficher_contour
else :
    from OpenCv_Camera.CameraFinal.ManipCam import ident_image
    from OpenCv_Camera.CameraFinal.ManipCam import afficher_contour


import numpy as np
class ThreadAutomatique(threading.Thread):
    def __init__(self):
        threading.Thread.__init__(self)
        print("Thread Créé")
        self.already = False

    def run(self):
        self.mode_auto = True
        self.already = True
        cpt = 0
        while self.mode_auto: 
            # succes, img = cap.read()

            # markerIds, markerCorners, tvecs = ident_image(img)

            # cv2.imshow('Img',img)
            time.sleep(1)
            # if cv2.waitKey(5) == ord('q'):
            #     break
            cpt+=1
            print("bonjour",cpt)
    
    def arret(self):
        self.mode_auto = False

class Automatique:
    def __init__(self):
        self.cthread = None
        self.auto = False

    def modeAuto(self):
        if not self.auto :
            self.cthread = ThreadAutomatique()
            self.cthread.start()
            self.auto = True
            
    def modeManuel(self):
        self.cthread.arret()
        self.cthread = None
        self.auto = False
