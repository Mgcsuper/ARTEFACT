import numpy as np
import cv2
import time
from Traitement_image import ident_image, centrageBalise

from lib import GetDistance
import bibMoteur as Engine

class Carthographie() :

    def __init__(self, cap, detectMarker, getDistance, run, rotate) :
        self.rayon = 200
        self.M = Engine.MotorDriver()
        self.margeFrame = 40 # marge pour considérer que la balise est bien centrée dans l'image
        self.margeDistance = 10 # marge pour considérer que le robot est bien centrée dans le cercle
        self.balise = [False] * 6 # liste qui détermine si les balises ont été vues ou non
        self.cpt = 0 # compteur de balise
        self.angle = [45, 90, 135, 225, 270, 315] # liste des angles auxquels se trouvent les balises
        self.carte = {} # dictionnaire qui associe chaque balise à son angle
        self.cap = cap # objet opencv camera
        self.centerFrame = self.cap.get(self.cap.CAP_PROP_FRAME_WIDTH) / 2 # le milieu de l'image (en largeur)
        self.detectMarker = detectMarker # nécessite une fonction qui prend en argument une caméra et renvoit les marqueurs (cv2.aruco.detectMarkers)
        self.rotate = self.M.Tourner_angle # nécessite une fonction qui prend en argument un angle et fais tourner le robot de cet angle (algébrique)
        self.getDistance = GetDistance # nécessite une fonction qui prend en argument une caméra et renvoie la distance au marker en face
        self.run = run # nécessite une fonction qui prend en argument une distance et avance le robot de cette distance (en se dirigeant de préférence vers le marker)

        self.speed = 50
        self.a = 12   # coeficient correcteur pour le run "auto" entre 0 et 100 
        self.b = 5   # autre facteur correcteur
        self.d = 80   # facteur prend en compte la distance 
        # turn = a*sign(my)*my**2 + b*my  -> lorsque la balise est centré à gauche, my est négatif et le robot tourne à gauche

        self.inertie = 0.4
        self.temps_rotation = 0.1

    def detection_1_balise(self) :
        corners, ids = self.detectMarker(self.cap) # détection de balise
        while ids == None : # tant qu'on a rien trouvé on continue à chercher
            self.rotate(2)
            corners, ids = self.detectMarker(self.cap)
        for id in ids : 
            if self.balise[id] or id >= 9: # on ne s'intéresse qu'aux balises jamais vues et avec un id <= 9
                self.detection_1_balise()
            # debug : vérifier si le centre est bien celui que l'on veut etc...
            center = np.mean(corners[0], axis=0)
            if (self.centerFrame - self.margeFrame < center[0] < self.centerFrame + self.margeFrame).all() :
                self.balise[id] = True
                self.carte[id] = self.angle[self.cpt]
                self.cpt = self.cpt + 1
                return # on ne s'intéresse qu'à une seule balise

    def avancer_au_milieu(self) :
        distance = self.getDistance(self.cap, 10)
        self.rayon = distance / 2 # récupérer le rayon du cercle de marker
        self.run_to_balise(10, self.rayon)
        

    def run_to_balise(self, Balise, distance):
        tmp = time.time()
        recherche = True

        succes, img = self.cap.read()
        img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        markerIds, markerCorners, tvecs = ident_image(img_g)

        try :
            while recherche:
                if markerIds == None:
                    markerIds = []
                for i in range(len(markerIds)):
                    if markerIds[i] == Balise :
                        dist = np.linalg.norm(tvecs[i]) * 100
                        mx, my = centrageBalise(markerCorners[i][0], np.shape(img_g)) # mx vertical, my horizontal (entre -1 et 1)
                        avancer = True
                        break
                    else :
                        avancer = False

                if not avancer :
                    if 0 < time.time() - tmp < 0.4 : 
                        self.M.Stop()
                    elif 0 < time.time() - tmp : # < 0.5 : 
                        self.M.run(0, -30)
                        tmp = time.time() + self.temps_rotation

                else :
                    tmp = time.time() + self.inertie
                    if dist > distance :
                        self.M.run(self.speed, self.d*(self.a*my*abs(my) + self.b*my)/(dist + 20) + 3) # 3 est un léger facteur de correction (speed et turn entre -100 et 100)
                    else :
                        recherche = False
        
        except :
            self.M.Stop()
            print("erreur")
  


    def cartographier(self) :
        self.avancer_au_milieu()
        self.rotate(10)
        for _ in range(3) :
            self.rotate(40)
            self.detection_1_balise()
        self.rotate(80)
        for _ in range(3) :
            self.detection_1_balise()
            self.rotate(40)

