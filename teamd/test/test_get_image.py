import cv2
# from modules.Traitement_image_manuel import ident_image, centrageBalise

import numpy as np
import glob 

import numpy as np


# dictionary = cv2.aruco.Dictionary_get(cv2.aruco.DICT_6X6_50)
dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_50)
#parameters =  cv2.aruco.DetectorParameters_create()
parameters =  cv2.aruco.DetectorParameters()
#detector = cv2.aruco.ArucoDetector(dictionary, parameters)

GREEN = (0, 255, 0)
RED = (0, 0, 255)


largeur = 5                 # largeur des QR code que l'on va utiliser en centimètre
distance_calibrage = 20     # distance du QR code lors du calibrage
largeur_virtuel = 328       # largeur du QR code (de largeur 5cm) en pixel à une distance de 20cm


fonts = cv2.FONT_HERSHEY_COMPLEX


distor = np.array([[ 0.0660678760, 0.964953287,  0.00660581003, 0.00816706084, -10.8454136]])    
'''Coefficient de distortion'''

mtx = np.array([[2135.44014, 0.0, 622.466421],
 [0.0, 2155.45494, 578.105665],
 [0.0, 0.0, 1.0]]) 
'''Matrice de la caméra'''
size_of_marker =  0.05 # longueur du marqueur en mètre

def afficher_contour(img, corners):
    corn = corners[0]
    cv2.line(img, (int(corn[0][0]), int(corn[0][1])),(int(corn[1][0]), int(corn[1][1])), GREEN, 2)
    cv2.line(img, (int(corn[1][0]), int(corn[1][1])),(int(corn[2][0]), int(corn[2][1])), GREEN, 2)
    cv2.line(img, (int(corn[2][0]), int(corn[2][1])),(int(corn[3][0]), int(corn[3][1])), GREEN, 2)
    cv2.line(img, (int(corn[3][0]), int(corn[3][1])),(int(corn[0][0]), int(corn[0][1])), GREEN, 2)

def afficher_distance(img, position, dist, ID):
    po = (int(position[0]), int(position[1]))
    cv2.putText(img, f"{int(dist)} CM, {ID} ID", po, fonts, 0.6, RED, 2)

def FocalLength(measured_distance, real_width, width_in_rf_image):      # simple reglèe de trois
    focal_length = (width_in_rf_image* measured_distance)/ real_width
    return focal_length

def Distance_finder(Focal_Length, real_face_width, face_width_in_frame):    # simple reglèe de trois
    distance = (real_face_width * Focal_Length)/face_width_in_frame
    return distance

def distancePoint(pt1,pt2):     # distance entre deux point en pixel
    return ((pt1[0]-pt2[0])**2 + (pt1[1]-pt2[1])**2)**(1/2)


def centrageBalise(markerCorners, shape):
    mx = 0      # vertical
    my = 0      # horizontal
    for i in range(4):
        my += markerCorners[i][0]
        mx += markerCorners[i][1]

    return (mx/4) / shape[0], (my/4) / shape[1]


distance_focal = FocalLength(distance_calibrage, largeur, largeur_virtuel)

def ident_image(img):
    markerCorners, markerIds, rejectedCandidates = cv2.aruco.detectMarkers(img, dictionary, parameters=parameters)
    rvecs, tvecs, trash = cv2.aruco.estimatePoseSingleMarkers(markerCorners, size_of_marker , mtx, distor)

    # pour faire apparaitre sur l'image les contour vert et la distance et l'ID en rouge
    if markerIds != None:
        for i in range(len(markerIds)) :
            afficher_contour(img, markerCorners[i])

            dist = np.linalg.norm(tvecs[i]) * 100
            afficher_distance(img, markerCorners[i][0][0], dist, markerIds[i][0])
    
    return markerIds, markerCorners, tvecs



    

cap = cv2.VideoCapture(0)
tmp = None  # 

while True: 
    succes, img = cap.read()
    img_h = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ret,img_g=cv2.threshold(img_h,100,255,cv2.THRESH_BINARY)
    markerIds, markerCorners, tvecs = ident_image(img_g)

    if markerIds != None:
        tmp = markerIds 
        mx, my = centrageBalise(markerCorners[0][0], np.shape(img_g)) # mx vertical, my horizontal

    cv2.imshow('Img',img_g)

    if cv2.waitKey(5) == ord('q'):
        break
  

# Release and destroy all windows before termination
cap.release()

cv2.destroyAllWindows()
