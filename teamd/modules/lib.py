import cv2
import numpy as np

from Traitement_image import centrageBalise, ident_image


def GetDistance(cap, balise):
    succes, img = cap.read()
    img_g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    markerIds, markerCorners, tvecs = ident_image(img_g)

    if markerIds != None:
        for i in range(len(markerIds)):
            if markerIds[i] == balise :
                return np.linalg.norm(tvecs[i]) * 100