import cv2
import time
import numpy as np


cap = cv2.VideoCapture(0)
images= []
patternSize = [6, 4]
while len(images) < 20:
    ret, frame = cap.read()
    if not ret:
        exit()
    cv2.imshow("tt",frame)
    res, _ = cv2.findChessboardCorners(frame, patternSize, None)
    if res:
        images.append(frame)
        time.sleep(2)

    if cv2.waitKey(1) & 0xFF == 27:
        exit()

# Définissez les paramètres de la calibration
criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
pattern_size = (6 , 4) # Taille du motif (nombre de coins internes)

# Préparez les objets pour la calibration
objp = np.zeros((pattern_size[0] * pattern_size[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:pattern_size[0], 0:pattern_size[1]].T.reshape(-1, 2)

# Liste pour stocker les points du monde réel et les points d'image de chaque image
objpoints = []  # Points 3D du monde réel
imgpoints = []  # Points 2D dans l'image

for img in images:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Recherchez les coins internes de l'échiquier
    ret, corners = cv2.findChessboardCorners(gray, pattern_size, None)

    if ret:
        objpoints.append(objp)
        corners2 = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
        imgpoints.append(corners2)

# Calibrez la caméra
ret, cameraMatrix, distCoeffs, rvecs, tvecs = cv2.calibrateCamera(objpoints, imgpoints, gray.shape[::-1], None, None)

# Enregistrez les paramètres de calibration pour une utilisation ultérieure
np.savez("calibration_params.npz", cameraMatrix=cameraMatrix, distCoeffs=distCoeffs)
print(cameraMatrix)
print(distCoeffs)
if rvecs is not None and tvecs is not None:
    distance = np.linalg.norm(tvecs)


'''
matrice de calibration
[[2135.44014, 0,  622.466421]
 [0, 2155.45494, 578.105665]
 [0, 0, 1]]
 
 coeff de distortion
[[ 0.0660678760, 0.964953287,  0.00660581003, 0.00816706084, -10.8454136]]
  
  '''