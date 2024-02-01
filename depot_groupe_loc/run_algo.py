import sys

from depot_groupe_loc.Algorithme.cartographie_generique import *
from depot_groupe_loc.Algorithme.deplacement import *

from depot_groupe_loc.http_server.threader import *

# TEMPS_MORT = 10 #secondes
EN_DEPLACEMENT = 0 
SUR_BALISE = 1
PROBLEME = 2

class Algo() :

    def __init__(self, rotate, run, getDistance, detectMarker, id_robot, Moteur) :
        self.deplacement = Deplacement(rotate, run, getDistance)
        self.rotate = rotate
        self.run = run
        self.getDistance = getDistance
        self.id_robot = id_robot
        self.carte = None
        self.cycles_disjoints = None
        self.detectMarker = detectMarker
        self.M = Moteur


    def algosolo(self) :
        if self.id_robot == 0 :
            cartographie = Carthographie(self.detectMarker, self.getDistance, self.run, self.rotate, self.M)
            cartographie.cartographier()
            self.carte = cartographie.carte.copy()
            print(self.carte)
            lien = cartographie.verifier_cycles(self.carte)
            self.carte["cycles_disjoints"] = lien
            set_map(self.carte)
            while not send_map():
                pass
            print("carte envoyer")
        else :
            while True:
                self.carte = get_map().copy()
                if self.carte != None:
                    print("Carte recue")
                    break


        setter(state = EN_DEPLACEMENT)
        self.deplacement.avancer_au_milieu() # on avance au milieu du cercle avant de chercher la premiere balise
        setter(state = SUR_BALISE)
        self.rotate(angle(self.carte[self.deplacement.next_balise(0, self.id_robot)], 0))
        setter(state = EN_DEPLACEMENT)
        self.deplacement.run_next_balise(0, self.id_robot)
        setter(state = SUR_BALISE, current_marker = self.deplacement.next_balise(0, self.id_robot))
        derniere_balise = None
        for j in range(4) :
            derniere_balise = self.next_cycle(self.deplacement, self.id_robot, self.carte, self.carte["cycles_disjoints"], j % 2)
            self.deplacement.sortie(self.carte, derniere_balise, self.id_robot, not self.carte["cycles_disjoints"])


    # def next_cycle(self, parité):
    #     """ id_robot est un entier entre 0 et 4, spécifique à chaque robot 
    #         dico_carto est le dictionnaire issu de la cartographie
    #         cycle_joint est un booléen exprimant si les cycles sont joints, 1 : disjoints et 0 : joints
    #         parité est un booléen exprimant la parité du cycle que l'on souhaite effectuer, 0 : pair et 1 : impair """

    #     if parité and self.id_robot % 2 :
    #         if not self.cycles_disjoints :
    #             attendre_impair()
    #         else : 
    #             attendre_pair()
                    
    #     elif not parité and not self.id_robot % 2 : 
    #         if not self.cycles_disjoints : 
    #             attendre_pair()
    #         else :
    #             attendre_impair()
    #     else :
    #         return
        
    #     depart = getter(self.id_robot).balise_actuelle
    #     arrivee = self.deplacement.next_balise(depart, self.id_robot)
    #     setter(state = EN_DEPLACEMENT, current_marker = depart, next_marker = arrivee)
    #     self.deplacement.run_next_balise(depart, self.id_robot)
    #     setter(current_marker=arrivee, state=SUR_BALISE)
    #     self.deplacement.rotate_next_balise(depart, arrivee, self.carte, self.id_robot)
    #     return arrivee
            

    # def algoprincipal(self) :
    #     if self.id_robot == 0 :
            
    #         cartographie = Carthographie(self.detectMarker, self.getDistance, self.run, self.rotate)
    #         cartographie.cartographier()
    #         self.carte = cartographie.carte.copy()
    #         lien = cartographie.verifier_cycles(self.carte)
    #         self.carte["cycles_disjoints"] = lien
    #         set_map(self.carte)
    #         send_map()
    #     else :
    #         self.carte = get_map().copy()

    #     setter(state = EN_DEPLACEMENT)
    #     self.deplacement.avancer_au_milieu() # on avance au milieu du cercle avant de chercher la premiere balise
    #     setter(state = SUR_BALISE)
    #     self.rotate(angle(self.carte[self.deplacement.next_balise(0, self.id_robot)], 0))
    #     setter(state = EN_DEPLACEMENT)
    #     self.deplacement.run_next_balise(0, self.id_robot)
    #     setter(state = SUR_BALISE, current_marker = self.deplacement.next_balise(0, self.id_robot))
    #     derniere_balise = None
    #     for j in range(4) :
    #         derniere_balise = self.next_cycle(self.deplacement, self.id_robot, self.carte, self.carte["cycles_disjoints"], j % 2)
    #     self.deplacement.sortie(self.carte, derniere_balise, self.id_robot, not self.carte["cycles_disjoints"])


    