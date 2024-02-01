
def verifier_cycles(dic) :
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
		if lst_rangee[1] % 2== lst_rangee[2] % 2 : #cycle à droite
			return True
		if lst_rangee[1] % 2==lst_rangee[5] % 2 : #cycle en haut à droite
			return True

	if lst_rangee[1] % 2 == lst_rangee[2] % 2 == lst_rangee[3] % 2 : #cycle en bas à droite
		return True
	
	return False
