import cv2
import numpy as np
import time
from utils import get_color
from PIL import Image

yellow = (0,255,255)
wCam, hCam = 640, 480
pTime , cTime =0,0

cap = cv2.VideoCapture(1)
cap.set(3,wCam)
cap.set(4,hCam)

while True:
    success, image = cap.read()
    hsvimage = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
    lowerLimit, upperLimit = get_color(color = yellow)
    mask = cv2.inRange(hsvimage, lowerLimit, upperLimit)
    
    mask_ = Image.fromarray(mask)
    bbox = mask_.getbbox()
    if bbox is not None:
        x1,y1,x2,y2 = bbox 

        image = cv2.rectangle(image, (x1,y1),(x2,y2),(0,255,0),4)   
    
    cTime = time.time()
    fps = 1/(cTime-pTime)
    pTime= cTime

    cv2.putText(image,"fps: {:.2f}".format(fps),(10,50),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),1)
    cv2.imshow("IMAGE", image)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()