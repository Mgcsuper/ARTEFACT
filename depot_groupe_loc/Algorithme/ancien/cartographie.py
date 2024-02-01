import cv2
import numpy as np
from lib.motor_driver import lib as motor_driver

motor_driver.Motor_Init()

width = 0
center = [0,0]
a = 40
balise = [False, False, False, False, False, False]
print("c parti mon kiki")
k = 0
angle = [45, 90, 135, 225, 270, 315]
carte = {}
# Charger la matrice de la caméra et les coefficients de distorsion
camera_matrix = np.array([[9.98959663e+02, 0.00000000e+00, 3.46126547e+02],
                        [0.00000000e+00, 1.01847840e+03, 4.27762559e+02],
                        [0.00000000e+00, 0.00000000e+00, 1.00000000e+00]])

dist_coeffs = np.array([[0.10869466, -0.06803221, 0.01151074, 0.00871622, 0.17318728]])

# Initialiser le détecteur ArUco
aruco_dict = cv2.aruco.Dictionary_get(cv2.aruco.DICT_6X6_50)
parameters = cv2.aruco.DetectorParameters_create()
distance = 100
# Capture vidéo
cap = cv2.VideoCapture(0)



ret, frame = cap.read()
height, width, _ = frame.shape
center=[width/2,height/2]

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

# Détection des marqueurs ArUco sur l'image
corners, ids, _ = cv2.aruco.detectMarkers(gray, aruco_dict, parameters=parameters)


def detection_1_balise():
    z=k
    center = (0,0)
    while a==k:
        motor_driver.rotation (100,2,motor_driver.RIGHT)
        if ids != None:
            for i in range(len(ids)):
                if ids[i] != 10 and ids[i] != 9:
                center = np.mean(corners[i][0], axis=0)
                if width / 2 - a < center[0] < width / 2 + a and height / 2 - a < center[1] < height / 2 + a and ids[i] < 9 :
                    if not balise[ids[i]]:
                        balise[ids[i]]==True
                        carte[ids[i]] = angle[k]
                        k = k + 1

def avancer_au_milieu():
    distance = 100
    rayon = 50
    rvecs, tvecs, _ = cv2.aruco.estimatePoseSingleMarkers(corners, 0.049, camera_matrix, dist_coeffs)
    #recupere rayon cercle
    if ids != None:
        for i in range(len(ids)):
            if ids[i] == 10:
                if rvecs is not None and tvecs is not None:
                    distance = np.linalg.norm(tvecs[i])
                    print(f"Distance to ArUco marker {ids[i]}: {distance} meters")
                    center = np.mean(corners[i][0], axis=0)
    rayon = distance/2
    #avance au milieu
    while distance > rayon:

        # Détection des marqueurs ArUco sur l'image prétraitée
        center=[width/2,height/2]
        if ids is not None:
            # Dessiner les marqueurs détectés
            cv2.aruco.drawDetectedMarkers(frame, corners, ids)

            rvecs, tvecs, _ = cv2.aruco.estimatePoseSingleMarkers(corners, 0.049, camera_matrix, dist_coeffs)

            # Afficher la distance, vérifier si le centrage
            if rvecs is not None and tvecs is not None:
                for i in range(len(ids)):
                    if ids[i] == 10 : #ignore toutes les balises sauf la 10
                        distance = np.linalg.norm(tvecs[i])
                        print(f"Distance to ArUco marker {ids[i]}: {distance} meters")
                        center = np.mean(corners[i][0], axis=0)
                    if width / 2 - a < center[0] < width / 2 + a and height / 2 - a < center[1] < height / 2 + a:
                        print(f"ArUco marker {ids[i]} is at the center of the image")
        centre = (width / 2 - a < center[0]) and (center[0] < width/2 +a)
        if (ids != None):
            if centre:
                print("j avance")
                motor_driver.Motor(motor_driver.UP, 70)
            elif width / 2 - a > center[0]:
                motor_driver.rotation (100,5,motor_driver.LEFT)
                print("je tourne à gauche pour centrer")
            elif center[0] > width/2 +a:
                motor_driver.rotation (100,5,motor_driver.RIGHT)
                print("je tourne à droite pour centrer")
    return rayon

def cartographie():
    rayon_cercle = avancer_au_milieu()
    #rajouter une partie pour avancer au milieu du cercle
    motor_driver.rotation (100,10,motor_driver.RIGHT)
    for i in range(3):
        motor_driver.rotation (100,40,motor_driver.RIGHT) 
        detection_1_balise()
    motor_driver.rotation (100,80,motor_driver.RIGHT)
    for i in range(3):
        motor_driver.rotation (100,40,motor_driver.RIGHT)
        detection_1_balise()
    return carte
rayon_cercle = avancer_au_milieu()
motor_driver.rotation (100,10,motor_driver.RIGHT)
for i in range(3):
    motor_driver.rotation (100,40,motor_driver.RIGHT) 
    detection_1_balise()
motor_driver.rotation (100,80,motor_driver.RIGHT)
for i in range(3):
    detection_1_balise()
    motor_driver.rotation (100,40,motor_driver.RIGHT)
print (carte)
