import cv2
import mediapipe as mp
import time

wCam , hCam = 640,480
cTime, pTime = 0,0
mpFaceDetection = mp.solutions.face_detection
mpDraw = mp.solutions.drawing_utils
faceDetection = mpFaceDetection.FaceDetection()



cap = cv2.VideoCapture(1)
cap.set(3, wCam)
cap.set(4,hCam)

while True:
    success, image = cap.read()
    imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = faceDetection.process(imageRGB)
    print(results)
    if results.detections:
        for id,detection in enumerate(results.detections):
            #mpDraw.draw_detection(image,detection)
            
            # print(detection)
            # print(detection.location_data.relative_bounding_box)
            #print(detection.location_data.relative_bounding_box)
            bboxC = detection.location_data.relative_bounding_box
            ih, iw, ic = image.shape
            bbox = int(bboxC.xmin * iw), int(bboxC.ymin * ih), \
                    int(bboxC.width *iw), int(bboxC.height * ih)
            
            cv2.rectangle(image, bbox, (255,0,255),2,2)
            cv2.putText(image, f"{int(detection.score[0] * 100)}%",(bbox[0],bbox[1]-20),cv2.FONT_HERSHEY_COMPLEX,1,(255,0,255),1)
            


    cTime = time.time()
    fps = 1/(cTime- pTime)
    pTime = cTime
    cv2.putText(image, "fps: {:.2f}".format(fps),(10,50),cv2.FONT_HERSHEY_COMPLEX,1,(0,255,0),1)
    cv2.imshow("IMAGE", image)
    cv2.waitKey(1)
    cv2.destroyAllWindows()