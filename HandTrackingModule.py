# HandTrackingModule.py
import cv2
import mediapipe as mp

class handDetector:
    def __init__(self, mode=False, maxHands=2, modelComplexity=1,
                 detectionCon=0.5, trackCon=0.5):
        self.mode = mode
        self.maxHands = maxHands
        self.modelComplexity = modelComplexity
        self.detectionCon = detectionCon
        self.trackCon = trackCon

        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.maxHands,
            model_complexity=self.modelComplexity,
            min_detection_confidence=self.detectionCon,
            min_tracking_confidence=self.trackCon,
        )
        self.mpDraw = mp.solutions.drawing_utils

    def findHands(self, img, draw=True):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)
        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                if draw:
                    self.mpDraw.draw_landmarks(img, handLms,
                                               self.mpHands.HAND_CONNECTIONS)
        return img


    def fingersUp(self, lmList):
        """
        Returns a list with 1 if a finger is up, 0 if down.
        Order: [Thumb, Index, Middle, Ring, Pinky]
        """
        fingers = [0, 0, 0, 0, 0]
        if len(lmList) == 0:
            return fingers

        # Thumb: compare x of tip (4) and joint (3)
        if lmList[4][1] > lmList[3][1]:
            fingers[0] = 1

        # Other fingers: tip y < pip y (since y grows down)
        tips = [8, 12, 16, 20]
        pips = [6, 10, 14, 18]
        for i in range(4):
            if lmList[tips[i]][2] < lmList[pips[i]][2]:
                fingers[i + 1] = 1

        return fingers


    def findDistance(self, p1, p2, img=None, lmList=None, draw=True,
                    r=8, t=3):
        """
        Calculate the Euclidean distance between two landmarks.

        Returns: (length:int, img, (x1,y1), (x2,y2), (cx,cy))
        """
        if lmList is None or len(lmList) == 0:
            return 0, img, (0, 0), (0, 0), (0, 0)

        x1, y1 = lmList[p1][1], lmList[p1][2]
        x2, y2 = lmList[p2][1], lmList[p2][2]
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

        length = int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5)

        if draw and img is not None:
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), t)
            cv2.circle(img, (x1, y1), r, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), r, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (cx, cy), r, (0, 0, 255), cv2.FILLED)

        return length, img, (x1, y1), (x2, y2), (cx, cy)


    


    def findPosition(self, img, handNo=0, draw=True):
        lmList = []
        bbox = []
        if self.results.multi_hand_landmarks:
            myHand = self.results.multi_hand_landmarks[handNo]
            h, w, c = img.shape
            xList, yList = [], []
            for id, lm in enumerate(myHand.landmark):
                px, py = int(lm.x * w), int(lm.y * h)
                xList.append(px)
                yList.append(py)
                lmList.append([id, px, py])
                if draw:
                    cv2.circle(img, (px, py), 3, (0, 0, 255), cv2.FILLED)
            xmin, xmax = min(xList), max(xList)
            ymin, ymax = min(yList), max(yList)
            bbox = (xmin, ymin, xmax, ymax)
            if draw:
                cv2.rectangle(img, (xmin - 20, ymin - 20),
                              (xmax + 20, ymax + 20),
                              (0, 255, 0), 2)
        return lmList, bbox
