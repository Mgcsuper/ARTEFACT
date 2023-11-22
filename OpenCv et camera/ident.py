import cv2 as cv
import glob 

dictionary = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_6X6_50)
parameters =  cv.aruco.DetectorParameters()
detector = cv.aruco.ArucoDetector(dictionary, parameters)

images = glob.glob('images/*.png')
for img in images:
    image = cv.imread(img)
    markerCorners, markerIds, rejectedCandidates = cv.aruco.detectMarkers(image, dictionary, parameters=parameters)
    
if int(markerIds) % 2 == 0:
    print("La balise est paire")
elif markerIds % 2 == 1:
    print("La balise est impaire")
    
''' print(markerCorners, markerIds, rejectedCandidates)
print(markerIds)''' 
