import cv2
import glob 
import time
import threading

if __name__ == "__main__":
    from ManipCam import ident_image
    from ManipCam import afficher_contour
    
    import sys 
    sys.path.append("../../Moteur")
    import bibMoteur as Engine
    
else :
    from OpenCv_Camera.CameraFinal.ManipCam import ident_image
    from OpenCv_Camera.CameraFinal.ManipCam import afficher_contour
    #import Moteur.bibMoteur as Engine

import numpy as np


class ThreadAutomatique(threading.Thread):
    def __init__(self, Moteur):
        self.M = Moteur
        threading.Thread.__init__(self)
        print("Thread Créé")
        self.already = False



    def strategie1(self):
        cap = cv2.VideoCapture(0)
        partie = 0
        deb = time.time()

        while self.mode_auto: 

            succes, img = cap.read()

            markerIds, markerCorners, tvecs = ident_image(img)

            if markerIds is None :
                if time.time() - deb > 0.3 :
                    if time.time() - deb > 0.5:
                        deb = time.time()
                    self.M.Tourner(1,0)
                else :
                    self.M.Stop()

            else :
                self.M.Stop()
                distance = np.linalg.norm(tvecs[0]) * 100
                print(markerIds)
                print(distance)
                time.sleep(0.5)
                if partie == 0 and markerIds[0][0] % 2 == 1:
                    print(partie)
                    print(distance)
                    print("\n")
                    self.M.Avancer(30,0.2)
                    if distance <= 70:
                        partie = 1
                        self.M.Stop()
                        time.sleep(0.5)
                elif partie == 1 and markerIds[0][0] % 2 == 0:
                    self.M.Avancer(30,0.2)
                    if distance <= 70:
                        self.mode_auto = False
                else :
                    self.M.Tourner(1,0)

                
                

    def strategie0(self):
        cap = cv2.VideoCapture(0)
        partie = 0
        compte = 0

        while self.mode_auto: 

            succes, img = cap.read()

            markerIds, markerCorners, tvecs = ident_image(img)

            if markerIds is None :
                if compte > 5 :
                    self.M.Tourner(1,0.2)
                    self.M.Stop()
                    time.sleep(0.2)
                else :
                    self.M.Stop()
                    time.sleep(0.1)
                    compte += 1
            else:
                compte = 0
                distance = np.linalg.norm(tvecs[0]) * 100
                print(partie)
                print(distance)
                if partie == 0 and markerIds[0][0] % 2 == 1:
                    print(partie)
                    print(distance)
                    print("\n")
                    self.M.Avancer(30,0.2)
                    if distance <= 70:
                        partie = 1
                        self.M.Stop()
                        time.sleep(0.5)
                elif partie == 1 and markerIds[0][0] % 2 == 0:
                    self.M.Avancer(30,0.2)
                    if distance <= 70:
                        self.mode_auto = False
                else :
                    self.M.Tourner(1,0)

        cap.release()
        #cv2.destroyAllWindows()
    
    def strategie2(self):
        cap = cv2.VideoCapture(0)

        while self.mode_auto: 

            succes, img = cap.read()
            
            self.M.Stop()
            time.sleep(0.1)
            markerIds, markerCorners, tvecs = ident_image(img)
            self.M.Stop()
            time.sleep(0.1)


            if markerIds is None :
                self.M.Tourner(1,0.2)
                time.sleep(0.2)
            else:
                self.M.Avancer(50, 0.2)

        cap.release()
        #cv2.destroyAllWindows()

    def run(self):
        print('is runing')
        self.mode_auto = True
        self.already = True

        self.strategie1()

    
    def arret(self):
        self.mode_auto = False

class Automatique:
    def __init__(self, Moteur):
        self.M = Moteur
        self.cthread = None
        self.auto = False

    def modeAuto(self):
        if not self.auto :
            self.cthread = ThreadAutomatique(self.M)
            self.cthread.start()
            self.auto = True
            
    def modeManuel(self):
        if self.auto :
            self.cthread.arret()
            self.cthread = None
            self.auto = False
            self.M.Stop()

if __name__ == "__main__":
    M = Engine.MotorDriver()
    a = Automatique(M)
    a.modeAuto()