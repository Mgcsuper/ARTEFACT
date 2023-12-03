import cv2 as cv
import glob 

import numpy as np

dictionary = cv.aruco.Dictionary_get(cv.aruco.DICT_6X6_50)
#dictionary = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_6X6_50)
parameters =  cv.aruco.DetectorParameters_create()
#parameters =  cv.aruco.DetectorParameters()

#detector = cv.aruco.ArucoDetector(dictionary, parameters)


GREEN = (0, 255, 0)
RED = (0, 0, 255)


largeur = 5                 # largeur des QR code que l'on va utiliser en centimètre
distance_calibrage = 20     # distance du QR code lors du calibrage
largeur_virtuel = 328       # largeur du QR code (de largeur 5cm) en pixel à une distance de 20cm


fonts = cv.FONT_HERSHEY_COMPLEX


distor = np.array([[ 0.159745702, -0.758973669, -0.00186614215e-03,  0.00432801264, -3.73756371]])    
'''Coefficient de distortion'''

mtx = np.array([[2085.21943, 0.00000000, 674.996149],
 [0.00000000, 2092.31711, 525.762732],
 [0.00000000, 0.00000000, 1.00000000]]) 
'''Matrice de la caméra'''

size_of_marker =  0.05 # longueur du marqueur en mètre

def afficher_contour(img, corners):
    corn = corners[0]
    cv.line(img, (int(corn[0][0]), int(corn[0][1])),(int(corn[1][0]), int(corn[1][1])), GREEN, 2)
    cv.line(img, (int(corn[1][0]), int(corn[1][1])),(int(corn[2][0]), int(corn[2][1])), GREEN, 2)
    cv.line(img, (int(corn[2][0]), int(corn[2][1])),(int(corn[3][0]), int(corn[3][1])), GREEN, 2)
    cv.line(img, (int(corn[3][0]), int(corn[3][1])),(int(corn[0][0]), int(corn[0][1])), GREEN, 2)

def afficher_distance(img, position, dist, ID):
    po = (int(position[0]), int(position[1]))
    cv.putText(img, f"{int(dist)} CM, {ID} ID", po, fonts, 0.6, RED, 2)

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
    markerCorners, markerIds, rejectedCandidates = cv.aruco.detectMarkers(img, dictionary, parameters=parameters)
    rvecs, tvecs, trash = cv.aruco.estimatePoseSingleMarkers(markerCorners, size_of_marker , mtx, distor)

    # pour faire apparaitre sur l'image les contour vert et la distance et l'ID en rouge
    if markerIds != None:
        for i in range(len(markerIds)) :
            afficher_contour(img, markerCorners[i])

            dist = np.linalg.norm(tvecs[i]) * 100
            afficher_distance(img, markerCorners[i][0][0], dist, markerIds[i][0])
    
    return markerIds, markerCorners, tvecs



    


