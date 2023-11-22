import cv2
from ident import ident_image

cap = cv2.VideoCapture(0)
num = 0

tmp = None  # 

while True: 
    succes, img = cap.read()

    id = ident_image(img)
    if tmp != id:
        tmp = id 
        print(tmp)

    # cv2.imshow('Img',img)

    #if cv2.waitKey(5) == ord('q'):
    #    break
  

# Release and destroy all windows before termination
cap.release()

cv2.destroyAllWindows()
