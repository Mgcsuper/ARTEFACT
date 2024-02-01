import cv2

from modules.bibMoteur import *
from modules.Traitement_image import *

liste_B = [1,2,3]
cap = cv2.VideoCapture(0)
M = MotorDriver()

def run_to_balise(Balise, distance):
        recherche = True

        speed = 50
        a = 12   # coeficient correcteur pour le run "auto" entre 0 et 100 
        b = 5   # autre facteur correcteur
        d = 80   # facteur prend en compte la distance 
        tmp = time.time()

        inertie = 0.4
        temps_rotation = 0.07

        succes, img = cap.read()
        img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        markerIds, markerCorners, tvecs = ident_image(img_g)

        try :
            while recherche:
                if markerIds == None:
                    markerIds = []
                for i in range(len(markerIds)):
                    if markerIds[i] == Balise :
                        dist = np.linalg.norm(tvecs[i]) * 100
                        mx, my = centrageBalise(markerCorners[i][0], np.shape(img_g)) # mx vertical, my horizontal (entre -1 et 1)
                        avancer = True
                        break
                    else :
                        avancer = False

                if not avancer :
                    if 0 < time.time() - tmp < 0.4 : 
                        M.Stop()
                    elif 0 < time.time() - tmp : # < 0.5 : 
                        M.run(0, -30)
                        tmp = time.time() + temps_rotation

                else :
                    tmp = time.time() + inertie 
                    if dist > distance :
                        M.run(speed, d*(a*my*abs(my) + b*my)/(dist + 20) + 3) # 3 est un léger facteur de correction (speed et turn entre -100 et 100)
                    else :
                        recherche = False
        
        except :
            M.Stop()
            print("erreur")


def getDistance(cap, Balise):
    tmp = time.time
    succes, img = cap.read()
    img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    markerIds, markerCorners, tvecs = ident_image(img_g)
    if markerIds == None :
        markerIds = []
    while Balise not in markerIds and time.time - tmp < 0.5 :
        time.sleep(0.05)
        succes, img = cap.read()
        img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        markerIds, markerCorners, tvecs = ident_image(img_g)
        if markerIds == None :
            markerIds = []
    return np.linalg.norm(tvecs[i]) * 100


def avancer_au_milieu() :
    distance = getDistance(cap, 10)
    rayon = distance / 2 # récupérer le rayon du cercle de marker
    run_to_balise(10, rayon)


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

