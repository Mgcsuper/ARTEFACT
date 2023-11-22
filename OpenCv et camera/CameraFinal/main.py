import cv2 
import glob 
from cv2 import aruco
from fcts import ident_image
from fcts import afficher_contour
import numpy as np

GREEN = (0, 255, 0)
RED = (0, 0, 255)
fonts = cv2.FONT_HERSHEY_COMPLEX

dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_50)
parameters =  cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(dictionary, parameters)

distor = np.array([[ 0.159745702, -0.758973669, -0.00186614215e-03,  0.00432801264, -3.73756371]])    
'''Coefficient de distortion'''
mtx = np.array([[2085.21943, 0.00000000, 674.996149],
 [0.00000000, 2092.31711, 525.762732],
 [0.00000000, 0.00000000, 1.00000000]]) 
'''Matrice de la caméra'''
size_of_marker =  0.05 # longueur du marqueur en mètre

cap = cv2.VideoCapture(0)
num = 0

tmp = None  

while True: 
    succes, img = cap.read()

    id = ident_image(img)
    if tmp != id:
        tmp = id 
        print(tmp)
 
    cv2.imshow('Img',img)
    markerCorners, markerIds, rejectedCandidates = cv2.aruco.detectMarkers(img, dictionary, parameters=parameters)
    rvecs,tvecs, trash = aruco.estimatePoseSingleMarkers(markerCorners, size_of_marker , mtx, distor)
    
    if rvecs is not None and tvecs is not None:
        for i in range(len(markerIds)):
            distance = np.linalg.norm(tvecs[i])
            dist= distance * 100
            print("La distance est",dist,"cm")
            print(id)

    '''if markerCorners != ():
        afficher_contour(img, markerCorners)
        print(markerCorners)
        afficher_distance(img,dist,markerIds)''' 
    '''print(len(markerCorners),len(markerCorners[0]),len(markerCorners[0][0]),markerCorners[0][0][0])
    '''  

    ''' if markerCorners != ():
        afficher_contour(img, markerCorners)
        print(markerCorners)
        afficher_distance(img,dist,markerIds) '''

    if cv2.waitKey(5) == ord('q'):
        break
  

# Release and destroy all windows before termination
cap.release()

cv2.destroyAllWindows()

