import cv2
import time

from modules.Traitement_image import *
from modules.lib import getDistance, avancer_au_milieu, run_to_balise

cap = cv2.VideoCapture(0)
Balise = 5

distance = getDistance(cap, Balise)
while distance == -1 :
    distance = getDistance(cap, Balise)
print(distance)

time.sleep(0.2)

print("debut")
run_to_balise(cap, Balise, distance - 40)
print("arriver")

time.sleep(0.2)


"""

succes, img = cap.read()
img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
markerIds = []

# placement au début
while 10 not in markerIds :
    time.sleep(0.2)
    succes, img = cap.read()
    img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    markerIds, markerCorners, tvecs = ident_image(img_g)
    if markerIds == None:
        markerIds = []

for i in range(len(markerIds)):
    print(markerIds[i])
    if markerIds[i] == 10:
        diametre = np.linalg.norm(tvecs[i]) * 100

run_to_balise(10, diametre/2)

# fait les 3 balises 
for i in range(3):
    run_to_balise(liste_B[i], 25)
    M.run (-diametre/2)

"""