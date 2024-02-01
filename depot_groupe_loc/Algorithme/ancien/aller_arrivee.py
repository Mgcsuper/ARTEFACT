
from math import pi
import time
from deplacement import *
from ..http_server.threader import *

TEMPS_MORT = 10 #secondes
EN_DEPLACEMENT = 0 
SUR_BALISE = 1
PROBLEME = 2

def priorite_sortie(liste_priorites, depart) :
	"""renvoie la priorité du robot pour sortir
	0 -> sortie immédiate
	n -> je dois attendre de recevoir n signaux "je suis sorti" de la part des autres robots pour sortir à mon tour

	Args:
		liste_priorite: id des balises dans l'ordre de sortie optimal
		depart : id de la balise où se trouve le robot
	Returns:
		int: ordre de priorité, dans l'intervalle [0,4]
	"""
	i = 0
	while depart != liste_priorites[i] :
		i += 1
	return i 

def sortie(dico_balises, depart, myID, cycles_simultanés) :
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
    
# dico_test = {1:45, 2:90, 3:135, 4:225, 5:270, 6:315}
# dico_etats = {0: {'etat' : SUR_BALISE, 'b_actuelle' : 5, 'date' : time.time()}, 
# 			1: {'etat' : SUR_BALISE, 'b_actuelle' : 6, 'date' : time.time()},
# 			2: {'etat' : SUR_BALISE, 'b_actuelle' : 1, 'date' : time.time()},
# 			3: {'etat' : SUR_BALISE, 'b_actuelle' : 2, 'date' : time.time()},
# 			4: {'etat' : SUR_BALISE, 'b_actuelle' : 3, 'date' : time.time()}
# 			}
# print( sortie(dico_test, 3, dico_etats, 4, 1) )
# print( sortie(dico_test, 5, dico_etats, 0, 1) )
# print( sortie(dico_test, 2, dico_etats, 3, 1) )
# print( sortie(dico_test, 6, dico_etats, 1, 1) )
# print( sortie(dico_test, 1, dico_etats, 2, 1) )
	



#dico_test = {1:90, 2:315, 3:135, 4:45, 5: 225, 6: 270}
#print(priorite_sortie(dico_test, 5))
#print(priorite_sortie(dico_test, 3))
#print(priorite_sortie(dico_test, 6))
#print(priorite_sortie(dico_test, 1))
#print(priorite_sortie(dico_test, 2))
#print(priorite_sortie(dico_test, 4))s