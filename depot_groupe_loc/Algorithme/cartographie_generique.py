import time
from depot_groupe_loc.http_server.threader import *

EN_DEPLACEMENT = 0  
SUR_BALISE = 1
PROBLEME = 2

class Carthographie() :

    def __init__(self, detectMarker, getDistance, run, rotate, Moteur) :
        self.margeFrame = 40 # marge pour considérer que la balise est bien centrée dans l'image
        self.balise = [False] * 6 # liste qui détermine si les balises ont été vues ou non
        self.cpt = 0 # compteur de balise
        self.angle = [45, 90, 135, 225, 270, 315] # liste des angles auxquels se trouvent les balises
        self.carte = {} # dictionnaire qui associe chaque balise à son angle
        self.detectMarker = detectMarker # nécessite une fonction qui prend en argument une caméra et renvoit les ids des marqueurs (cv2.aruco.detectMarkers)
        self.rotate = rotate # nécessite une fonction qui prend en argument un angle et fais tourner le robot de cet angle (algébrique)
        self.getDistance = getDistance # nécessite une fonction qui prend en argument une caméra et un id, et renvoie la distance au marker id
        self.run = run  # nécessite une fonction qui prend en argument une distance, une caméra et un id de balise, et avance le robot de cette distance (en se dirigeant de préférence vers le marker)
        self.rayon = -1     # rayon du cercle
        self.M = Moteur

    def detection_1_balise(self) :
        ids = self.detectMarker() # détection de balise
        if ids is not None :
            for id in ids[0] : 
                if id <= 6 :
                    if not self.balise[id-1] :
                        self.balise[id-1] = True
                        self.carte[id] = self.angle[self.cpt]
                        self.cpt = self.cpt + 1
                        return # on ne s'intéresse qu'à une seule balise
        self.rotate(3)
        time.sleep(0.1)
        self.detection_1_balise()

    def avancer_au_milieu(self) :
        distance = self.getDistance(10)
        while distance == -1 :
            distance = self.getDistance(10)
        print(10, "OK", distance)

        tmp = time.time()
        while time.time() - tmp < 3 :
            self.M.run(50, 1)
        self.M.Stop()

        self.rayon = distance / 2 # récupérer le rayon du cercle de marker
        self.run(10, self.rayon)
        print("end")

    def cartographier(self) :
        print(0)
        setter(state = EN_DEPLACEMENT)
        print(1)
        self.avancer_au_milieu()
        print(2)
        setter(state = SUR_BALISE)
        for _ in range(2) :
            self.rotate(42)
            for _ in range(3) :
                self.detection_1_balise()
                print(self.carte)
                self.rotate(42)

    def verifier_cycles(self, dic) :
        """
        Cette fonction regarde si les cycles sont sécants ou non (si on peut lancer les 2 cycles en même temps sans danger)
        Elle retourne True s'il n'y a pas de danger à les lancer en même temps, False sinon

        Args:
            dic (dictionnaire): dictionnaire issu de la cartographie, sous la forme {idAruco : angle en deg à droite de la balise 10}
        """
        lst_rangee = [0] * 6 	# on va mettre les balises dans l'ordre du cercle
                                # lst_rangee est telle que son j-ième élément soit le code aruco de la balise Mj
        for id in range(1, 7) :
            ordre = dic[id] // 45 - 1 # calcule le placement de la balise grâce à son angle
            if ordre > 2 : 
                ordre -= 1  # le pas n'est pas de 45° entre chaque balise, on saute de 90° entre les balises 3-4, ce qui fausse le placement de 1 à partir de la 4e balise
            print(ordre, lst_rangee)
            lst_rangee[ordre] = id - 1
        
        # 3 partitions contigües du disque sont possibles, il suffit de tester 3 cas
        if lst_rangee[0] % 2 == lst_rangee[1] % 2 :
            if lst_rangee[1] % 2 == lst_rangee[2] % 2 : #cycle à droite
                return True
            if lst_rangee[1] % 2 == lst_rangee[5] % 2 : #cycle en haut à droite
                return True

        if lst_rangee[1] % 2 == lst_rangee[2] % 2 == lst_rangee[3] % 2 : #cycle en bas à droite
            return True
        
        return False

