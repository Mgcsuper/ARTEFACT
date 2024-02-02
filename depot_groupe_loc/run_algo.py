import sys

from depot_groupe_loc.Algorithme.cartographie_generique import *
from depot_groupe_loc.Algorithme.centre_deplacement import *

from depot_groupe_loc.http_server.threader import *
from depot_groupe_loc.Algorithme.etat import *

def attendre_pair() : 
    pass
    # etat_0 = getter(0).etat
    # etat_2 = getter(2).etat
    # etat_4 = getter(4).etat
    # while etat_0 == EN_DEPLACEMENT or etat_2 == EN_DEPLACEMENT or etat_4 == EN_DEPLACEMENT :
    #     # attendre que les robots 0, 2 et 4 soient à une balise
    #     etat_0 = getter(0).etat
    #     etat_2 = getter(2).etat
    #     etat_4 = getter(4).etat

def attendre_impair() :
    pass
    # etat_1 = getter(1).etat
    # etat_3 = getter(3).etat
    # while etat_1 == EN_DEPLACEMENT or etat_3 == EN_DEPLACEMENT :
    #     # attendre que les robots 1 et 3 soient à une balise
    #     etat_1 = getter(1).etat
    #     etat_3 = getter(3).etat
 
class Algo() :

    def __init__(self, rotate, run, getDistance, detectMarker, id_robot, Moteur, go_back) :
        self.deplacement = Deplacement(rotate, run, getDistance)
        self.rotate = rotate
        self.run = run
        self.getDistance = getDistance
        self.id_robot = id_robot
        self.carte = None
        self.cycles_disjoints = None
        self.detectMarker = detectMarker
        self.M = Moteur
        self.rayon = 0
        self.go_back = go_back
        init_com(id_robot)


    def next_cycle(self, parité):
        """ id_robot est un entier entre 0 et 4, spécifique à chaque robot
            dico_carto est le dictionnaire issu de la cartographie
            cycle_joint est un booléen exprimant si les cycles sont joints, 1 : disjoints et 0 : joints
            parité est un booléen exprimant la parité du cycle que l'on souhaite effectuer, 0 : pair et 1 : impair """

        if parité and self.id_robot % 2 :
            if not self.cycles_disjoints :
                attendre_impair()
            else :
                attendre_pair()

        elif not parité and not self.id_robot % 2 :
            if not self.cycles_disjoints :
                attendre_pair()
            else :
                attendre_impair()
        else :
            return

        depart = getter(self.id_robot).balise_actuelle
        arrivee = self.deplacement.next_balise(depart, self.id_robot)
        setter(state = EN_DEPLACEMENT, current_marker = depart, next_marker = arrivee)
        self.deplacement.run_next_balise(depart, self.id_robot)
        setter(current_marker=arrivee, state=SUR_BALISE)
        self.deplacement.rotate_next_balise(depart, arrivee, self.carte)
        return arrivee

    def move_to_next_marker(self):
        init_marker = getter(self.id_robot).balise_actuelle
        next_maker = self.deplacement.next_balise(init_marker, self.id_robot)
        setter(state = EN_DEPLACEMENT)
        if self.id_robot != 0 : #suppose deja au centre pour la cartographie
            self.deplacement.avancer_au_milieu() # on avance au milieu du cercle avant de chercher la premiere balise
        print(next_maker)
        print(self.carte[1])
        angle = self.carte[next_maker] - self.carte[init_marker]
        self.rotate(angle)
        self.deplacement.run(next_maker, 20)
        setter(state = SUR_BALISE, current_marker = next_maker)

    def wait_for_turn(self):
        if self.id_robot == 0:
            return
        state = getter(self.id_robot - 1)
        while state == EN_DEPLACEMENT:
            state = getter(self.id_robot - 1)
        return


    def algosolo(self) :
        if self.id_robot == 0 :
            cartographie = Carthographie(self.detectMarker, self.getDistance, self.run, self.rotate, self.M)
            cartographie.cartographier()
            self.carte = cartographie.carte.copy()
            self.rayon = cartographie.rayon
            print(self.carte)
            lien = cartographie.verifier_cycles(self.carte)
            self.carte["cycles_disjoints"] = lien
            set_map(self.carte)
            #while not send_map():
            #    pass
            print("carte envoyer")
        else :
            while True:
                self.carte = get_map().copy()
                if self.carte != None:
                    print("Carte recue")
                    break


        setter(state = EN_DEPLACEMENT, current_marker = 0)
        self.wait_for_turn() #attendre que le robot avant soit place avant de partir
        self.move_to_next_marker()
        self.go_back(getter(self.id_robot).balise_actuelle, self.rayon)

        for _ in range(3):
            self.move_to_next_marker()
            self.move_to_next_marker()


        """
        attendre_pair() # attendre que tous les robots soient place avant de lancer les cycles
        attendre_impair()

        derniere_balise = None
        for j in range(2) :
            derniere_balise = self.next_cycle(j % 2)
        self.deplacement.sortie(self.carte, derniere_balise, self.id_robot, not self.carte["cycles_disjoints"])
        """
