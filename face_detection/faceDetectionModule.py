import cv2
import mediapipe as mp
import time


class faceDetector():
    def __init__(self, minDetectionCon= 0.5):
        self.minDetectioncon = minDetectionCon
        self.mpFaceDetection = mp.solutions.face_detection
        self.mpDraw = mp.solutions.drawing_utils
        self.faceDetection = self.mpFaceDetection.FaceDetection(self.minDetectioncon )

    def findFaces(self,image, draw = True):
        imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        self.results = self.faceDetection.process(imageRGB)
        # print(self.results)
        bboxs = []
        if self.results.detections:
            for id,detection in enumerate(self.results.detections):
                #mpDraw.draw_detection(image,detection)
                
                # print(detection)
                # print(detection.location_data.relative_bounding_box)
                #print(detection.location_data.relative_bounding_box)
                bboxC = detection.location_data.relative_bounding_box
                ih, iw, ic = image.shape
                bbox = int(bboxC.xmin * iw), int(bboxC.ymin * ih), \
                        int(bboxC.width *iw), int(bboxC.height * ih)
                bboxs.append([id, bbox,detection.score])
                if draw:
                    image = self.fancyDraw(image,bbox)
                    cv2.putText(image, f"{int(detection.score[0] * 100)}%",(bbox[0],bbox[1]-20),cv2.FONT_HERSHEY_COMPLEX,1,(255,0,255),1)
        return image , bboxs   

    
    def fancyDraw(self, image, bbox, l= 30, t = 4):
        x,y,w,h = bbox
        x1,y1 = x+w, y+h

        cv2.rectangle(image, bbox, (255,0,255),2,2)
        cv2.line(image,(x,y), (x+l,y),(255,0,255),t)
        cv2.line(image,(x,y), (x,y+l),(255,0,255),t)
        cv2.line(image,(x1,y), (x1-l,y),(255,0,255),t)
        cv2.line(image,(x1,y), (x1,y+l),(255,0,255),t)
        cv2.line(image,(x,y1), (x+l,y1),(255,0,255),t)
        cv2.line(image,(x,y1), (x,y1-l),(255,0,255),t)
        cv2.line(image,(x1,y1), (x1-l,y1),(255,0,255),t)
        cv2.line(image,(x1,y1), (x1,y1-l),(255,0,255),t)
        


        return image


def main():
    wCam , hCam = 640,480
    cTime, pTime = 0,0
    
    cap = cv2.VideoCapture(1)
    cap.set(3, wCam)
    cap.set(4,hCam)
    detector = faceDetector()

    while True:
        success, image = cap.read()
        image, bboxs = detector.findFaces(image)


        cTime = time.time()
        fps = 1/(cTime- pTime)
        pTime = cTime
        cv2.putText(image, "fps: {:.2f}".format(fps),(10,50),cv2.FONT_HERSHEY_COMPLEX,1,(0,255,0),1)
        cv2.imshow("IMAGE", image)
        cv2.waitKey(1)
        cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
