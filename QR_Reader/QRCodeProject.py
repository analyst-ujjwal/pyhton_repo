
import numpy as np
import cv2
from pyzbar.pyzbar import decode


wCam ,hCam = 640,480
cap = cv2.VideoCapture(1)
cap.set(3,wCam)
cap.set(4,hCam)

with open("/Users/ujjwalkumar/Desktop/myDataFile.text") as f:
  myDataList = f.read().splitlines()


while True:
  success, image = cap.read()
  for barcode in decode(image):
    print(barcode.data)
    myData = barcode.data.decode('utf-8')

    if myData in myDataList:
      myOutput = "AUTHORIZED "
      myColor = (0,255,0)
    else:
      myOutput = "UN-AUTHORIZED"
      myColor = (0,0,255)
    pts = np.array([barcode.polygon],np.int32)
    pts = pts.reshape((-1,1,2))
    cv2.polylines(image,[pts],True,myColor,2)
    pts2 = barcode.rect
    cv2.putText(image,myOutput,(pts2[0],pts2[1]),cv2.FONT_HERSHEY_SIMPLEX,0.9,myColor,2)


    cv2.imshow("Result", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
