
def next_balise(depart, num) :
	"""pour une balise de départ donnée, renvoie la prochaine destination du robot

	Args:
		depart (int): code aruco de la balise où est le robot, 0 pour départ
		num (int): numéro du robot dans l'ordre de départ (le premier a le numéro 0)
	"""
	dico = {0:{0:1, 1:3, 3:5, 5:9}, 
         1:{0:2, 2:4, 4:6, 6:9}, 
         2:{0:3, 3:5, 5:1, 1:9}, 
         3:{0:4, 4:6, 6:2, 2:9}, 
         4:{0:5, 5:1, 1:3, 3:9}} #dico = {numRobot : {balise 1:balise à rejoindre après Balise 1, balise 2: ...}}
	return dico[num][depart]

#dico_test = {1:90, 2:315, 3:135, 4:45, 5: 225, 6: 270}
#print(next_balise(5, 1))