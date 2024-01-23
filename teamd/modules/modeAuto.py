import cv2
import glob 
import time
import threading
import numpy as np

from modules.Traitement_image import ident_image, centrageBalise, afficher_contour
import modules.bibMoteur as Engine




class ThreadAutomatique(threading.Thread):
    def __init__(self, Moteur):
        self.M = Moteur
        threading.Thread.__init__(self)
        print("Thread Créé")
        self.already = False
    

    def strategie6_generique(self):
        speed = 50
        a = 12   # coeficient correcteur pour le run "auto" entre 0 et 100 
        b = 5   # autre facteur correcteur
        d = 80   # facteur prend en compte la distance 
        # turn = a*sign(my)*my**2 + b*my  -> lorsque la balise est centré à gauche, my est négatif et le robot tourne à gauche
        avancer = True
        cap = cv2.VideoCapture(0)
        tmp = time.time()

        inertie = 0.4
        temps_rotation = 0.1


        while self.mode_auto: 
            succes, img = cap.read()

            if not succes :
                print("Erreur de lecture")
                pass
            
            img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            markerIds, markerCorners, tvecs = ident_image(img_g)

            if markerIds is None :
                if 0 < time.time() - tmp < 0.4 :
                    self.M.Stop()
                elif 0 < time.time() - tmp : # < 0.5 : 
                    self.M.run(0, -30)
                    tmp = time.time() + temps_rotation
                
                    

            else :
                distance= np.linalg.norm(tvecs[0]) * 100
                mx, my = centrageBalise(markerCorners[0][0], np.shape(img_g)) # mx vertical, my horizontal (entre -1 et 1)

                if avancer == True : 
                    tmp = time.time() + inertie
                    if distance > 25 :
                        self.M.run(speed, d*(a*my*abs(my) +b*my)/(distance + 20) + 3) # 3 est un léger facteur de correction (speed et turn entre -100 et 100)
                    else :
                        pass
                else :
                    pass



    def run(self):
        print('is runing')
        self.mode_auto = True
        self.already = True

        self.strategie6_generique()

    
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