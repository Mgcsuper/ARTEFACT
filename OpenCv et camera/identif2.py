import cv2
import glob 

dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_50)
parameters =  cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(dictionary, parameters)
cap = cv2.VideoCapture(0)
num = 0

while cap.isOpened():
 
    succes, img = cap.read()

    k = cv2.waitKey(5)

    if k == 27:
        break
    elif k == ord('i'): # wait for keys to save and exit
        cv2.imwrite('images/img' + str(num) + '.png', img)
        print("image saved!")
        num += 1
        markerCorners, markerIds, rejectedCandidates = cv2.aruco.detectMarkers(img, dictionary, parameters=parameters)
        if markerIds % 2 == 0:
            print("La balise est paire")
        elif markerIds % 2 == 1:
            print("La balise est impaire")

    cv2.imshow('Img',img)
    
    if cv2.waitKey(1) and 0xFF ==ord('o'):
        break

# Release and destroy all windows before termination
cap.release()

cv2.destroyAllWindows()