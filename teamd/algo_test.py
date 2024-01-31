import cv2

from modules.bibMoteur import *
from modules.Traitement_image import *

liste_B = [1,2,3]
cap = cv2.VideoCapture(0)
M = MotorDriver()

def run_balise(Balise, D) :
    run = True

    speed = 50
    a = 12   # coeficient correcteur pour le run "auto" entre 0 et 100 
    b = 5   # autre facteur correcteur
    d = 80   # facteur prend en compte la distance 
    # turn = a*sign(my)*my**2 + b*my  -> lorsque la balise est centré à gauche, my est négatif et le robot tourne à gauche
    avancer = False
    
    tmp = time.time()

    inertie = 0.4
    temps_rotation = 0.1

    try :
        while run: 
            succes, img = cap.read()

            img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            markerIds, markerCorners, tvecs = ident_image(img_g)

            if markerIds is None :
                if 0 < time.time() - tmp < 0.4 :
                    M.Stop()
                elif 0 < time.time() - tmp : # < 0.5 : 
                    M.run(0, -30)
                    tmp = time.time() + temps_rotation
                

            else :
                b = 0
                for i in range(len(markerIds)) :
                    if markerIds[i] == Balise :
                        b = i
                        avancer = True
                        break
                    else :
                        avancer = False
    
                distance= np.linalg.norm(tvecs[b]) * 100
                mx, my = centrageBalise(markerCorners[b][0], np.shape(img_g)) # mx vertical, my horizontal (entre -1 et 1)

                if avancer == True : 
                    tmp = time.time() + inertie
                    if distance > D :
                        M.run(speed, d*(a*my*abs(my) +b*my)/(distance + 20) + 3) # 3 est un léger facteur de correction (speed et turn entre -100 et 100)
                    else :
                        run = False
                else :
                    pass

    except :
        M.Stop()
        print("erreur")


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
        Dist10 = np.linalg.norm(tvecs[i]) * 100

run_balise(10, Dist10/2)

# fait les 3 balises 
for i in range(3):
    run_balise(liste_B[i], 25)
    M.run (-Dist10/2)

