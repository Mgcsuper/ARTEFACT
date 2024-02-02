import threading
from datetime import datetime,timezone
import time
from copy import deepcopy
""" import sys              #           sys permet d'importer des chemins d'accès vers d'autres librairies

                                ### /!\ Parties à compléter ###
sys.path.append("<Entrer les chemins d'accès des modules à importer>")
sys.path.append("<Entrer les chemins d'accès des modules à importer>")   """
#....

#from "<nom du module de détection/contrôle>" import "<nom de la fonction de contrôle et de détection>" as control
import depot_groupe_loc.http_server.http_sender as sender
import depot_groupe_loc.http_server.http_server as hserver
import depot_groupe_loc.http_server.encodings as encodings

my_id = -1
my_robot = None
lock = threading.Lock()
lock_myrobot = threading.Lock()
map = None
robot_list = None

class robot:
    def __init__(self,id):
        self.id = id
        self.balise_actuelle = -1
        self.balise_suivante = -1
        self.etat = -1
        self.date = -1
        self.distance = -1
    def debug(self):
        print(f" id: {self.id}; balise actuelle: {self.balise_actuelle} balise_suivante: {self.balise_suivante} etat: {self.etat} date: {self.date}")
    def write(self, balise_actuelle, balise_suivante, etat, date, distance):
        if self.date <= date:
            self.balise_actuelle = balise_actuelle
            self.balise_suivante = balise_suivante
            self.etat = etat
            self.date = date
            self.distance = distance
    def print(self):
        print(f" id: {self.id}; balise actuelle: {self.balise_actuelle} balise_suivante: {self.balise_suivante} etat: {self.etat} date: {self.date}")

def _update(data):
    """Update l'état enregistré du robot lors de la réception d'un message"""
    # if not data["id"] or not data["current"] or not data["next"] or not data["distance"] or not data["date"]:
    #     print("Wrong format")
    #     return False

    global lock
    global robot_list
    with lock:
        id, current, next, state, date, distance = encodings.recevoir_message(data)
        if date < robot_list[id - 1].date:
            return False
        robot_list[id - 1].write(current, next, state, date, distance)
    return True


def _update_map(data):
    """Sauvegarde la carte dans le threader (nécessaire pour la passer au threader)"""
    global map
    map = encodings.decoder_dico(data)

def _receive():
    """Initialise le serveur"""
    hserver._start_server(_update, _update_map)

def _send():
    """Envoie en boucle l'état du robot à tout le monde"""
    global lock_myrobot
    while True:
        with lock_myrobot:
            message = encodings.encoder_message(my_id, my_robot.balise_actuelle,
                                            my_robot.balise_suivante,
                                            my_robot.etat,
                                            my_robot.date,
                                            my_robot.distance)
        sender._sendEveryone(message, my_id)
        time.sleep(1)  # import time

def send_map():
    """Encode et envoie la carte"""
    enc_map = encodings.encoder_dico(map)
    sender._sendEveryoneMap(enc_map, my_id)

#my_id =


def init_com(mid):
    """Commence les différentes threads et initialise le dictionnaire des robots"""
    global my_id
    global my_robot
    global robot_list
    my_id = mid
    robot_1 = robot(1)
    robot_2 = robot(2)
    robot_3 = robot(3)
    robot_4 = robot(4)
    robot_5 = robot(5)

    robot_list = [robot_1, robot_2, robot_3, robot_4, robot_5]
            #ici on crée deux threads, target permet de viser la fonction qui va s'éxecuter dans le thread en question
    t_send = threading.Thread(target = _send)
    t_receive = threading.Thread(target = _receive)
    my_robot = deepcopy(robot_list[my_id-1])
    t_receive.start()
    t_send.start()

def getter(target_id):
    """Extrait l'état d'un robot"""
    if target_id == my_id:
        with lock_myrobot:
            return deepcopy(my_robot)
    with lock:
        copy = deepcopy(robot_list[target_id-1])
    return copy

def setter( current_marker = None,
            next_marker = None, state = None, date = None, distance = None ):
    """Sauvegarde l'état du robot qu'on lui passe"""
    global my_robot
    global lock_myrobot

    with lock_myrobot:
        if current_marker is None : current_marker = my_robot.balise_actuelle
        if next_marker is None :next_marker = my_robot.balise_suivante
        if state is None : state = my_robot.etat
    if date is None:
        date = datetime.now(timezone.utc).timestamp()
    with lock_myrobot:
        if distance is None : distance = my_robot.distance
        my_robot.write(current_marker,next_marker,state,date, distance)

def get_map():
    """Obtient la carte sauvegardée dans threader"""
    map_copy = deepcopy(map)
    return map_copy

def set_map(map_in):
    """Met la valeur de la carte dans threader"""
    global map
    map = deepcopy(map)