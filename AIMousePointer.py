import cv2
import numpy as np
import time
import HandTrackingModule as htm
import autopy
from numpy.random import default_rng

##########################
wCam, hCam = 640, 480
pTime = 0
x1 = y1 = x2 = y2 = None
frameR = 100
smoothening =7
plocX , plocY= 0,0
clocX, clocX= 0,0
##########################

cap = cv2.VideoCapture(1)
cap.set(3, wCam)
cap.set(4, hCam)

face_casscade = face_casscade = cv2.CascadeClassifier("/Users/ujjwalkumar/Desktop/python/haarcascade_frontalcatface_extended.xml")
detector = htm.handDetector(maxHands=1)
wScr, hScr = autopy.screen.size()

while True:
    ret, img = cap.read()
    if ret != True:
        break
    
    image = detector.findHands(img)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_casscade.detectMultiScale(gray, 1.1, 5)
    for (x,y,w,h) in faces:
        cv2.rectangle(img, (x,y), (x+w, y+h), (0,255,0), 2) 


    lmList, bbox = detector.findPosition(img)
    if len(lmList) != 0:
        x1,y1 = lmList[8][1:]
        x2,y2 = lmList[12][1:]

        

        fingers = detector.fingersUp(lmList)
        print(fingers)
        cv2.rectangle(img, (frameR, frameR),(wCam- frameR, hCam- frameR), (0,0,255),2)

        if fingers[1]==1 and fingers[2]==0 and fingers[0]==0 and fingers[3]==0 and fingers[4]==0:

            x3 = np.interp(x1, (frameR,wCam- frameR), (0,wScr))
            y3 = np.interp(y1, (frameR,hCam- frameR), (0,hScr))
            clocX = plocX + (x3-plocX)/smoothening
            clocY = plocY + (y3-plocY)/smoothening


            autopy.mouse.move(wScr - clocX,clocY)
            cv2.circle(img, (x1,y1),15, (255,0,0), cv2.FILLED)
            plocX, plocY = clocX, clocY


        if fingers[1]==1 and fingers[2]==1 and fingers[0]==0 and fingers[3]==0 and fingers[4]==0:
            lenth, img,_,_,(cx,cy) = detector.findDistance(8,12,img , lmList)
            print(lenth)
            if lenth<40:
                cv2.circle(img, (cx,cy),15, (0,255,0), cv2.FILLED)
                autopy.mouse.click()

    cTime = time.time()
    fps = 1/(cTime - pTime)
    pTime = cTime
    cv2.putText(img, "FPS: {:.2f}".format(fps), (10, 40),cv2.FONT_HERSHEY_SIMPLEX,1, (255,0,0),2)


    cv2.imshow("Window", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    cv2.destroyAllWindows()