import cv2
face_casscade = cv2.CascadeClassifier("/Users/ujjwalkumar/Desktop/haarcascade_frontalcatface_extended.xml")
eye_casscade = cv2.CascadeClassifier("/Users/ujjwalkumar/Desktop/haarcascade_eye.xml")
smile_casscade = cv2.CascadeClassifier("/Users/ujjwalkumar/Desktop/haarcascade_smile.xml")


cap = cv2.VideoCapture(1)
if not cap.isOpened():
    raise IOError("Cannot open webcam")
while True:

    ret, frame = cap.read()
    if not ret:
        print("Could not grab frame")
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_casscade.detectMultiScale(gray, 1.1, 5)
    for (x,y,w,h) in faces:
        cv2.rectangle(frame, (x,y) , (x+w, y+h), (0,255,0), 2)

        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]


        eyes = eye_casscade.detectMultiScale(roi_gray, 1.1, 10)
        if len(eyes) > 0:
            cv2.putText(frame, "Eyes detected", (x, y-30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,0,0),2)

        smiles = smile_casscade.detectMultiScale(roi_gray, 1.7, 20)
        if len(smiles) > 0:
            cv2.putText(frame, "Smiles detected", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,0,0),2)

        cv2.imshow("Smile face detector" , frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
cap.release()
cv2.destroyAllWindows()
