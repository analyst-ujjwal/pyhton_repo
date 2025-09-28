
import numpy as np
import cv2
from pyzbar.pyzbar import decode


wCam ,hCam = 640,480
cap = cv2.VideoCapture(1)
cap.set(3,wCam)
cap.set(4,hCam)
while True:
  success, image = cap.read()
  for barcode in decode(image):
    print(barcode.data)
    myData = barcode.data.decode('utf-8')
    pts = np.array([barcode.polygon],np.int32)
    pts = pts.reshape((-1,1,2))
    cv2.polylines(image,[pts],True,(255,0,255),2)
    pts2 = barcode.rect
    cv2.putText(image,myData,(pts2[0],pts2[1]),cv2.FONT_HERSHEY_SIMPLEX,0.9,(255,0,255),2)


    cv2.imshow("Result", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
