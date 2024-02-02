
from math import pi
import time
from depot_groupe_loc.http_server.threader import *
from depot_groupe_loc.Algorithme.etat import *

class Deplacement() :
    
    def __init__(self, rotate, run, getDistance) :
        self.dicoDeplacement = {0:{0:1, 1:3, 3:5, 5:9}, 
                                1:{0:2, 2:4, 4:6, 6:9}, 
                                2:{0:3, 3:5, 5:1, 1:9}, 
                                3:{0:4, 4:6, 6:2, 2:9}, 
                                4:{0:5, 5:1, 1:3, 3:9}} # dico = {numRobot : {balise 1 : balise à rejoindre après Balise 1, balise 2: ...}}
        self.rotate = rotate # nécessite une fonction qui prend en argument un angle et fais tourner le robot de cet angle (algébrique)
        self.run = run # nécessite une fonction qui prend en argument une distance, une caméra et un id de balise, et avance le robot de cette distance (en se dirigeant de préférence vers le marker)
        self.getDistance = getDistance # nécessite une fonction qui prend en argument une caméra et un id, et renvoie la distance au marker id

    # contenu de aller_telle_balise.py
    def next_balise(self, depart, num) :
        """pour une balise de départ donnée, renvoie la prochaine destination du robot

        Args:
            depart (int): code aruco de la balise où est le robot, 0 pour départ
            num (int): numéro du robot dans l'ordre de départ (le premier a le numéro 1)
        """
        print("next balise",self.dicoDeplacement[num][depart])
        return self.dicoDeplacement[num][depart]

    # reste
    def rotate_next_balise(self, B_depart, B_arrivee, carte) :
        angle = carte[B_arrivee] - carte[B_depart]
        self.rotate(angle)
        
    def run_next_balise(self, B_depart, num) :
        id = self.next_balise(B_depart, num)
        self.run(id, 25)

    def avancer_au_milieu(self) :
        distance = self.getDistance(10)
        rayon = distance / 2 # récupérer le rayon du cercle de marker
        self.run(10, abs(distance - rayon))

    def sortie(self, dico_balises, depart, myID, cycles_simultanés) :
        """
        Fonction à appeler à la fin du cycle, au moment où les robots doivent aller à la sortie
        A pour effet de faire attendre le robot jusqu'à ce que soit réellement son tour de bouger
        -> la fonction se termine quand il devient le plus prioritaire de tous
        
        Prend en compte :
        - la simultanéité -ou non- des cycles
        - la disparition d'un copaing tombé au combat
        
        A changer :
        - potentiellement le nom de la fonction de MAJ du dico d'état, MAJ_dico_etat(myID)
        - potentiellement le nom des paramètres correspondant au numéro de l'état renvoyé dans un message, EN_DEPLACEMENT et SUR_BALISE
        
        Args :
            dico_balises :
            depart : ID balise où le robot se trouve
            dico_etats : dico recensant les infos du dernier message reçu de chaque robot
            myID : mon id de robot
            cycles_simultanés : 1 si cycles se lancent en même temps, 0 sinon
        """
        ##définition de la liste copaings des robots dans le même cycle que moi (désignés par le terme copaing par la suite)
        if cycles_simultanés == 1 :
            copaings = [i for i in range(0,5)]
            copaings.remove(myID)
        else :
            if myID%2 == 0 :
                copaings = [0, 2, 4]
                copaings.remove(myID)
            else :
                copaings = [4-myID] #est égal à 1 ou 3, l'ID de l'autre dans le cycle
        ##définition de priorite_copaing, qui à chaque copaing associe sa priorité globale de sortie
        dico_inverse = {dico_balises[cle]: cle for cle in dico_balises}
        liste_priorites = [dico_inverse[225], dico_inverse[135], 
                        dico_inverse[270], dico_inverse[90],
                        dico_inverse[315], dico_inverse[45]] #liste ordonnée des id de balise par ordre de priorité
        
        priorite_copaing = {copaing : priorite_sortie(liste_priorites, getter(copaing).balise_actuelle) for copaing in copaings}
        myPriority = priorite_sortie(liste_priorites, depart)
        
        ##définition de la liste aSurveiller des copaings plus prioritaires que moi
        aSurveiller = [copaing for copaing in copaings if priorite_copaing[copaing]<myPriority]
        
        ##boucle où je regarde les déplacements des robots surveillés. 
        ##Dès qu'ils se mettent en mouvement, j'arrête de les surveiller 
        while aSurveiller != [] : 
            for copaing in aSurveiller :
                message = getter(copaing)
                if message.etat == EN_DEPLACEMENT :
                    balise_suivante = message.balise_suivante
                    if balise_suivante == 9 : #mon copaing est en train de rejoindre la balise d'arrivee
                        aSurveiller.remove(copaing)
                if message.etat == SUR_BALISE :
                    if message.balise_actuelle == 9 : #mon copaing est déjà arrivé à l'arrivée, je ne l'ai même pas vu partir !
                        aSurveiller.remove(copaing)
        
                #protocole de disparition
                date = message.date
                if time.time() - date >= TEMPS_MORT : #copaing a cessé de répondre depuis plus de TEMPS_MORT secondes...
                    aSurveiller.remove(copaing)
        self.run(9, 25)
