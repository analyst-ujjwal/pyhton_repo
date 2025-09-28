import cv2 
import mediapipe as mp
import time 
import faceDetectionModule as fdm






wCam , hCam = 640,480
cTime, pTime = 0,0
cap = cv2.VideoCapture(1)
cap.set(3,wCam)
cap.set(4,hCam)
detector = fdm.faceDetector()

while True:
    success, image = cap.read()
    if not success or image is None:
        print("⚠️ Could not read frame from camera")
        break
    image,bbox  = detector.findFaces(image)

    cTime = time.time()
    fps = 1/(cTime-pTime)
    pTime = cTime
    cv2.putText(image, "fps: {:.2f}".format(fps),(10,50),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),1)
    cv2.imshow("Image", image)
    cv2.waitKey(1)
    cv2.destroyAllWindows()
