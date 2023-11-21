import cv2 as cv
import glob 

dict = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_6X6_50)
parameters =  cv.aruco.DetectorParameters()
detector = cv.aruco.ArucoDetector(dict, parameters)

images = glob.glob('images/*.png')
for image in images:
    img = cv.imread(image)
    markerCorners, markerIds, rejectedCandidates = detector.detectMarkers(img)