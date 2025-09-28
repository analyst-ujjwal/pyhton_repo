import cv2
camera = cv2.VideoCapture(0)

while True:
  print("===============Choices===========")
  print("choose Options below: ")
  print("1. Open Camera")
  print("2. Record live")
  print("3. Quit")
  try:
    selection = int(input("Enter your choice: "))
  except ValueError:
    print("Please enter a number from 1_3.")
    continue
  if selection == 3:
    print("Exiting...")
    break

  if selection == 1:
    while True:
      success, image = camera.read()
      if not success:
        print("could not read image")
        break
      cv2.imshow("webcam feed", image)
      print(success)
      if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Exiting the programme")
        break
    camera.release()
    cv2.destroyAllWindows()

  elif selection == 2:

    frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
    frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))

    codec = cv2.VideoWriter_fourcc(*'XVID')
    recorder = cv2.VideoWriter("my_video.mp4",  codec, 30, (frame_width, frame_height))

    while True:
      success, image = camera.read()
      if not success:
        print("could not read image")
        break
      recorder.write(image) 
      cv2.imshow("Recording live", image)
      if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Exiting the programme")
        break
    camera.release()
    recorder.release()
    cv2.destroyAllWindows()
