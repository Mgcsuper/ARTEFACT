import pyzbar.pyzbar as pyzbar
import cv2

cap = cv2.VideoCapture(0)

out = cv2.VideoWriter("Video.mp4", cv2.VideoWriter_fourcc(*'mp4v'), 25, (640, 480))

ret, fra = cap.read()
qrcodes = pyzbar.decode(fra)

while len(qrcodes) == 0:

	ret, fra = cap.read()
	qrcodes = pyzbar.decode(fra)


print(qrcodes[0].data)