
from math import pi

def angle(A, B) :
    """
    Cette fonction permet de calculer l'angle d'incidence de la direction du robot par rapport à la balise
    On situe l'angle 0 à la perpendiculaire devant la balise. A droite de la balise se trouvent les angles positifs, à sa gauche les angles négatifs
    
    Args:
		A (float): angle (en degrés) cartographié de la balise autre que celle où se trouve le robot
		B (float): angle (en degrés) cartographié de la balise où se trouve le robot

    Returns:
        float : angle en radian
    """
    alpha = B - A
    coef = 1
    if alpha < 0 :
        coef = -1 #le coef permet d'avoir un alpha >0 si le robot arrive par la droite (en regardant du dessus) et <0 sinon
    return coef*(180-coef*alpha)/2 

def toupie(B_origine, B_depart, B_arrivee, dico) :
    """
    Avec la donnée des balises d'origine, de départ et d'arrivée, cet algo retourne l'angle théorique dont 
    il faut tourner pour se retrouver face à la balise suivante

	Args:
		B_origine (int): code Aruco de la balise que le robot a quittée pour arriver ici, VAUT 0 SI C'EST LE DEPART (le robot est passé par le centre du cercle)
		B_depart (int): code Aruco de la balise où se trouve le robot
		B_arrivee (int): code Aruco de la balise suivante pour le robot, VAUT 9 SI C'EST L'ARRIVEE
		dico (int): dictionnaire issu de la cartographie
    
    Returns :
	    float : angle dont doit tourner la voiture pour se positionner face à la balise de sortie, 
                positif si elle doit tourner vers la droite, négatif si elle doit tourner vers la gauche
	"""
    adresse_depart = dico[B_depart]
    
    #prévention des risques : si la balise précédente est le départ/l'arrivée
    if B_origine == 0 :
        adresse_origine = adresse_depart + 180 #a pour effet d'annuler angleDepart : le robot est arrivé sur la balise perpendiculairement
    else :
        adresse_origine = dico[B_origine]
    
    if B_arrivee == 9 :
        adresse_arrivee = (pi + pi/8)*180/pi
    else :
        adresse_arrivee = dico[B_arrivee]
    
    
    angleDepart =  angle(adresse_origine, adresse_depart) #voir détails dans la docstring de angle()
    angleArrivee =  angle(adresse_arrivee, adresse_depart)
    
    if angleArrivee > angleDepart :
        return -1*(180 + angleDepart - angleArrivee) #le calcul de l'angle est bon (si si tkt, j'ai vérifié 3 fois :') )
    else :
        return 180 - angleDepart + angleArrivee
    