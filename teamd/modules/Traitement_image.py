import cv2 
import glob 
from cv2 import aruco
import numpy as np

dictionary = cv2.aruco.Dictionary_get(cv2.aruco.DICT_6X6_50)
# dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_50)
parameters =  cv2.aruco.DetectorParameters_create()
# parameters =  cv2.aruco.DetectorParameters()
#detector = cv2.aruco.ArucoDetector(dictionary, parameters)

distor = np.array([[ 3.31603240e-02,  3.41938783e-01,  1.36904163e-03, -5.88488961e-03, -5.16432784e+00]])    
'''Coefficient de distortion'''

mtx = np.array([[1.19746019e+03, 0.00000000e+00, 3.18029602e+02],
[0.00000000e+00, 1.20020134e+03, 3.40555401e+02],
[0.00000000e+00, 0.00000000e+00, 1.00000000e+00]]) 
'''Matrice de la caméra'''

size_of_marker =  0.05 # longueur du marqueur en mètre


GREEN = (0, 255, 0)
RED = (0, 0, 255)
fonts = cv2.FONT_HERSHEY_COMPLEX


def afficher_contour(img, corners):
    corn = corners[0]
    cv2.line(img, (int(corn[0][0]), int(corn[0][1])),(int(corn[1][0]), int(corn[1][1])), GREEN, 2)
    cv2.line(img, (int(corn[1][0]), int(corn[1][1])),(int(corn[2][0]), int(corn[2][1])), GREEN, 2)
    cv2.line(img, (int(corn[2][0]), int(corn[2][1])),(int(corn[3][0]), int(corn[3][1])), GREEN, 2)
    cv2.line(img, (int(corn[3][0]), int(corn[3][1])),(int(corn[0][0]), int(corn[0][1])), GREEN, 2)

def afficher_distance(img, dist,position, ID):
    po = (int(position[0]), int(position[1]))
    cv2.putText(img, f"{int(dist)} CM, {ID} ID", po, fonts, 0.6, RED, 2)


def centrageBalise(markerCorners, shape):
    mx = 0      # vertical [-1,1]
    my = 0      # horizontal [-1,1]
    for i in range(4):
        my += markerCorners[i][0]
        mx += markerCorners[i][1]

    return 2*((mx/4) / shape[0] - 0.5), 2*((my/4) / shape[1] - 0.5)


def ident_image(img):
    markerCorners, markerIds, rejectedCandidates = cv2.aruco.detectMarkers(img, dictionary, parameters=parameters)
    rvecs, tvecs, trash = cv2.aruco.estimatePoseSingleMarkers(markerCorners, size_of_marker , mtx, distor)
    
    # pour faire apparaitre sur l'image les contour vert et la distance et l'ID en rouge
    if markerIds is not None and tvecs is not None:
        for i in range(len(markerIds)):
            distance = np.linalg.norm(tvecs[i]) * 50
            #print("La distance est",distance,"cm")
            #print(markerIds[i])

            # afficher_contour(img, markerCorners[i])
            # afficher_distance(img, distance, markerCorners[i][0][0], markerIds[i][0])
    
    
    return markerIds, markerCorners, tvecs

