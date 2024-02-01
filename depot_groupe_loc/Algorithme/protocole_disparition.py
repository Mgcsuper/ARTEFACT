import time
from parametres import *
from ..http_server.threader import *



def disparition(id_robot):
    """
    Cette fonction est appelée lorsque le robot qui l'appelle est arrivé à sa balise. 
    Il regarde le temps depuis le dernier message de chacun des autres robots. 
    Si ce temps est supérieur à TEMPS_MORT, on considère le robot comme mort. 
    """

    arrivee = time.time()
    temps = 0

    Liste_etats = [-1, -1, -1, -1, -1]
    Liste_etats[id_robot] = 1 # ce robot est déjà arrivé
    nb_arrives = 1

    while temps < TEMPS_MORT and nb_arrives < 5 : 
        for i in range(5) :
            if Liste_etats[i] != 1 :
                etat = getter(i).etat
                if etat == 1 : 
                    nb_arrives += 1
                Liste_etats[i] = etat
        temps = time.time() - arrivee
    
    if nb_arrives < 5 : 
        for i in range(5) : 
            if Liste_etats[i] != 1 :
                setter
    
    
    



