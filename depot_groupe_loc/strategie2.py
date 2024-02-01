import http_server.threader as t
import time

my_id = 1 ###/!\ ici chaque équipe doit définir son id
t.init_com(my_id) #Initialise la communication

#Indique que le robot est pret
t.setter(state=1)

#Attend que le robot precedent ait fini
while True:
    if my_id == 1:
        break #Le robot 0 part en premier

    #Recupere les infos du robot precedent
    robot = t.getter(my_id - 1)
    robot.print()
    if robot.etat == 1:
        break
    time.sleep(0.4)

#Le robot precedent a fini, on peut commencer
t.setter(state = 0) #On indique que le robot est en cours d'execution

#On fait le parcours
time.sleep(2)
print("Starting")
time.sleep(5)
print('Finished')

#On indique que le robot a fini
t.setter(state = 1)

