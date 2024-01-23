import numpy as np

class Carthographie() :

    def __init__(self, cap, detectMarker, getDistance, run, rotate) :
        self.margeFrame = 40 # marge pour considérer que la balise est bien centrée dans l'image
        self.margeDistance = 10 # marge pour considérer que le robot est bien centrée dans le cercle
        self.balise = [False] * 6 # liste qui détermine si les balises ont été vues ou non
        self.cpt = 0 # compteur de balise
        self.angle = [45, 90, 135, 225, 270, 315] # liste des angles auxquels se trouvent les balises
        self.carte = {} # dictionnaire qui associe chaque balise à son angle
        self.cap = cap # objet opencv camera
        self.centerFrame = self.cap.get(self.cap.CAP_PROP_FRAME_WIDTH) / 2 # le milieu de l'image (en largeur)
        self.detectMarker = detectMarker # nécessite une fonction qui prend en argument une caméra et renvoit les marqueurs (cv2.aruco.detectMarkers)
        self.rotate = rotate # nécessite une fonction qui prend en argument un angle et fais tourner le robot de cet angle (algébrique)
        self.getDistance = getDistance # nécessite une fonction qui prend en argument une caméra et renvoie la distance au marker en face
        self.run = run # nécessite une fonction qui prend en argument une distance et avance le robot de cette distance (en se dirigeant de préférence vers le marker)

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
        distance = self.getDistance(self.cap)
        rayon = distance / 2 # récupérer le rayon du cercle de marker
        while abs(distance - rayon) < self.margeDistance : # avance au milieu 
            self.run(distance - rayon)
            distance = self.getDistance(self.cap)
  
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

