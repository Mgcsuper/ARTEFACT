import cv2
import numpy as np
import time

from modules.Traitement_image import centrageBalise, ident_image
import modules.bibMoteur as Engine

M = Engine.MotorDriver()

def run_to_balise(cap, Balise, distance, dir):
    recherche = True
    avancer = False

    speed = 65
    a = 11   # coeficient correcteur pour le run "auto" entre 0 et 100 
    b = 5   # autre facteur correcteur
    d = 40   # facteur prend en compPINGte la distance 
    tmp = time.time()

    loin1 = 200      # 4m pour notre camera pourit
    loin2 = 320
    inertie = 0.5
    temps_rotation = 0.1

    succes, img = cap.read()
    if not succes :
        print("erreur de camera")
        exit()
    img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    markerIds, markerCorners, tvecs = ident_image(img)

    # try :
    while recherche:
        succes, img = cap.read()
        if not succes :
            print("erreur de camera")
            exit()
        img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        markerIds, markerCorners, tvecs = ident_image(img)
        
        if markerIds is None:
            markerIds = []
            avancer = False
        for i in range(len(markerIds)):
            if markerIds[i] == Balise :
                print("balise detecte")
                dist = np.linalg.norm(tvecs[i]) * 50
                mx, my = centrageBalise(markerCorners[i][0], np.shape(img)) # mx vertical, my horizontal (entre -1 et 1)
                avancer = True

        if not avancer :
            if 0 < time.time() - tmp < 0.4 : 
                M.Stop()
            elif 0 < time.time() - tmp :
                M.run(0, -30)
                tmp = time.time() + temps_rotation

        else :
            print("avance")
            print(dist)
            print(mx, my)
            if dist > loin2 and abs(my) < 0.35:
                inertie = 1.2
            elif dist > loin1 and abs(my) < 0.4:
                inertie = 0.8
            else :
                inertie = 0.5
            tmp = time.time() + inertie 
            if dir :
                if dist > distance :
                    M.run(speed, d*(a*my*abs(my) + b*my)/(dist/2 + 50) + 2) # 2 est un léger facteur de correction (speed et turn entre -100 et 100)
                else :
                    recherche = False
                    M.Stop()
            else :
                if dist < distance :
                    M.run(- speed, d*(a*my*abs(my) + b*my)/(dist/2 + 50) + 2) # 2 est un léger facteur de correction (speed et turn entre -100 et 100)
                else :
                    recherche = False
                    M.Stop()
    
    #except :
    #    M.Stop()
    #    print("erreur")


def getDistance(cap, Balise):
    tmp = time.time()

    succes, img = cap.read()
    if not succes :
        print("erreur de camera")
        exit()
    img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    markerIds, markerCorners, tvecs = ident_image(img_g)

    if markerIds is None :
        markerIds = []
    while (Balise not in markerIds) and (time.time() - tmp < 0.5) :
        time.sleep(0.05)
        succes, img = cap.read()
        if not succes :
            print("erreur de camera")
            exit()
        img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        markerIds, markerCorners, tvecs = ident_image(img_g)
        if markerIds is None :
            markerIds = []

    if markerIds == []:
        return -1
    else :
        for i in range(len(markerIds)):
            if markerIds[i] == Balise:
                return np.linalg.norm(tvecs[i]) * 50
    return -1


def avancer_au_milieu(cap, Balise) :
    distance = getDistance(cap, Balise)
    while distance == -1 :
        distance = getDistance(cap, Balise)
    rayon = distance / 2 # récupérer le rayon du cercle de marker
    run_to_balise(cap, Balise, rayon)