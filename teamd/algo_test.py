import cv2
import time

from modules.bibMoteur import MotorDriver
from modules.Traitement_image import *
from modules.lib import getDistance, avancer_au_milieu, run_to_balise

cap = cv2.VideoCapture(0)
M = MotorDriver()
Liste_Balise = [4,6,2, 9]

rayon = 230     # rayon du cercle en cm


tmp = time.time()
while time.time() - tmp < 3 :
    M.run(50, 1)
M.Stop()


time.sleep(0.1)


run_to_balise(cap, 10, rayon)
time.sleep(0.2)
print("Ok")

for i in range(len(Liste_Balise)):
    run_to_balise(cap, Liste_Balise[i], 30)
    print("end", i)
    time.sleep(0.2)

    if i < len(Liste_Balise) - 1:
        tmp = time.time()
        while time.time() - tmp < 3 :
            M.run(-50, -1.2)
        M.Stop()

        time.sleep(0.2)

