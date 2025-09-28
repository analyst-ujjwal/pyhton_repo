import cv2
import mediapipe as mp
import time

###############################


###############################


class handDetector():
    def __init__(self, mode = False, max_hands = 2, detection_conf = 0.5, track_conf = 0.5):
        self.mode = mode
        self.max_hands = max_hands
        self.detection_conf = detection_conf
        self.track_conf = track_conf 


        self.mpHands = mp.solutions.hands
        self.hands = self.hands = self.mpHands.Hands(
    static_image_mode=self.mode,
    max_num_hands=self.max_hands,
    min_detection_confidence=self.detection_conf,
    min_tracking_confidence=self.track_conf
)
        self.mpDraw = mp.solutions.drawing_utils

    def findHands(self, image,draw = True):

        imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imageRGB)
        #print(results.multi_hand_landmarks)

        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                if draw:
                    self.mpDraw.draw_landmarks(image, handLms, self.mpHands.HAND_CONNECTIONS)
        return image

    def findPosition(self,image, handNo = 0, draw = True):
        lmList = []
        if self.results.multi_hand_landmarks:
            my_hand = self.results.multi_hand_landmarks[handNo]
            for id, lm in enumerate(my_hand.landmark):
                # print(id, lm)
                h,w,c = image.shape
                cx, cy =int(lm.x*w), int(lm.y*h)
                # print(cx, cy)
                lmList.append([id,cx,cy])
                if draw:
                    cv2.circle(image, (cx,cy), 3,(0,0,255),cv2.FILLED)
        return lmList
        



def main():
    wCam, hCam  = 640,480 
    pTime = 0
    cTime = 0   
    cap = cv2.VideoCapture(1)
    cap.set(3,wCam)
    cap.set(4, hCam)
    detector = handDetector()
    while True:
        success, image = cap.read()
        image = detector.findHands(image)
        lmList = detector.findPosition(image)
        if len(lmList) != 0:
            print(lmList[4])



        cTime = time.time()
        fps = 1/(cTime-pTime)
        pTime = cTime
        cv2.putText(image , "FPS: {:.2f}".format(fps), (10,40),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0), 1)
        
        
        cv2.imshow("image", image)
        cv2.waitKey(1)
        cv2.imshow("image", image)
        cv2.waitKey(1)

if __name__ =="__main__":
    main()