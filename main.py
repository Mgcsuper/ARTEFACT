import cv2
import sys

sys.path.append('depot_groupe_loc/') 
from Algorithme.run_algo import *

sys.path.append('teamd/') 
from modules.lib import run_to_balise, getDistance



my_id = 0 # à changer pour chaque groupe
cap = cv2.VideoCapture(0)

def rotate(angle) :
    # à écrire par chaque groupe
    return

def run(distance, id) :
    return run_to_balise(cap, id, distance)

def getDistance(id) :
    # à écrire par chaque groupe
    return 10

def detectMarker() :
    # à écrire par chaque groupe
    return []

algo = Algo(rotate, run, getDistance, detectMarker, my_id)

algo.algosolo()
