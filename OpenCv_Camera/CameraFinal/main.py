import cv2
import glob 
import time
import threading

if __name__ == "__main__":
    from ManipCam import ident_image, centrageBalise
    from ManipCam import afficher_contour
    
    import sys 
    sys.path.append("../../Moteur")
    import bibMoteur as Engine
    
else :
    from OpenCv_Camera.CameraFinal.ManipCam import ident_image, CentrageCamera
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
                distance = np.linalg.norm(tvecs[0]) * 100
                if partie == 0 and markerIds[0][0] % 2 == 1:
                    self.M.Avancer(30,0.1)
                    if distance <= 70:
                        partie = 1
                        self.M.Stop()
                        time.sleep(0.5)
                elif partie == 1 and markerIds[0][0] % 2 == 0:
                    self.M.Avancer(30,0.1)
                    if distance <= 70:
                        self.mode_auto = False
                else :
                    self.M.Tourner(1,0)
                    
        self.M.Stop()

                
                

    def strategie0(self):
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
                distance = np.linalg.norm(tvecs[0]) * 100
                if partie == 0 and markerIds[0][0] % 2 == 1:
                    if distance < 150:
                        self.M.Avancer(30,0.1)
                    elif distance < 350:
                        self.M.Avancer(40,0.3)
                    else:
                        self.M.Avancer(70,0.3)


                    if distance <= 70:
                        partie = 1
                        self.M.Stop()
                        time.sleep(0.5)
                elif partie == 1 and markerIds[0][0] % 2 == 0:
                    if distance < 150:
                        self.M.Avancer(30,0.1)
                    elif distance < 350:
                        self.M.Avancer(40,0.3)
                    else:
                        self.M.Avancer(70,0.3)
                    if distance <= 70:
                        self.mode_auto = False
                else :
                    self.M.Tourner(1,0)
                    
        self.M.Stop()
    
    def strategie8(self):
        cap = cv2.VideoCapture(0)
        partie = 0
        deb = time.time()

        self.M.Avancer(30, 1)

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
                distance = np.linalg.norm(tvecs[0]) * 100
                if partie == 0 and markerIds[0][0] % 2 == 1:
                    if distance < 150:
                        self.M.Avancer(30,0.1)
                    elif distance < 350:
                        self.M.Avancer(40,0.3)
                    else:
                        self.M.Avancer(70,0.3)


                    if distance <= 70:
                        partie = 1
                        self.M.Stop()
                        time.sleep(0.5)
                    deb = time.time()
                elif partie == 1 and markerIds[0][0] % 2 == 0:
                    if distance < 150:
                        self.M.Avancer(30,0.1)
                    elif distance < 350:
                        self.M.Avancer(40,0.3)
                    else:
                        self.M.Avancer(70,0.3)
                    if distance <= 70:
                        self.mode_auto = False
                    deb = time.time()
                else :
                    if time.time() - deb > 0.3 :
                        if time.time() - deb > 0.5:
                            deb = time.time()
                            self.M.Tourner(1,0)
                        else :
                            self.M.Stop()
        
        self.M.Stop()
        self.M.Tourner(1, 1)
        self.M.Stop()
    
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

    def strategie6_generique(self):
        speed = 50
        a = 50   # coeficient correcteur pour le run "auto" entre 0 et 100 
        avancer = True
        cap = cv2.VideoCapture(0)
        tmp = time.time()

        while self.mode_auto: 
            succes, img = cap.read()
            img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            markerIds, markerCorners, tvecs = ident_image(img_g)

            if markerIds is None :
                if time.time() - tmp > 0.4 :
                    self.M.Tourner(1,0)
                if time.time() - tmp > 0.6:
                    self.M.Stop()
                    tmp = time.time()

            else :
                distance= np.linalg.norm(tvecs[i]) * 100
                mx, my = centrageBalise(markerCorners[0][0], np.shape(img_g)) # mx vertical, my horizontal

                if avancer == True : 
                    tmp = time.time() 
                    if distance > 20 :
                        # self.M.run(speed, a*my*abs(my))
                        pass
                    else :
                        pass
                else :
                    pass



    def run(self):
        print('is runing')
        self.mode_auto = True
        self.already = True

        self.strategie8()

    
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