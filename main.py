import cv2
import sys

from depot_groupe_loc.run_algo import *

sys.path.append('teamd/') 
from modules.lib import run_to_balise, getDistance
import modules.bibMoteur as Engine
from modules.Traitement_image import ident_image
 

my_id = 0 # à changer pour chaque groupe
cap = cv2.VideoCapture(0)
M = Engine.MotorDriver()

def rotate(angle) :
    # à écrire par chaque groupe
    return M.Tourner_angle(angle)

def run(id, distance) :
    return run_to_balise(cap, id, distance, True)

def go_back(id, distance):
    return run_to_balise(cap, id, distance, False)

def getDistance_(id) :
    # à écrire par chaque groupe
    return getDistance(cap, id)

def detectMarker() :
    # à écrire par chaque groupe
    succes, img = cap.read()
    if not succes :
        print("erreur de camera")
        exit()
    img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    markerIds, markerCorners, tvecs = ident_image(img)

    return markerIds


algo = Algo(rotate, run, getDistance_, detectMarker, my_id, M, go_back)
algo.algosolo()
