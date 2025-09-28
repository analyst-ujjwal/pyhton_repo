import cv2
import os
file_path = input("Enter file path:")
image = cv2.imread(file_path)
if image is None:
  print("Image not found")
else:
  print("Image Loaded Successfully!!")
while True:
  print("===============Choices===========")
  print("choose Options below: ")
  print("1. circle")
  print("2. line")
  print("3. rectangle")
  print("4. text")
  selection = int(input("Enter your choice: "))
  if selection ==1:
    center_str = input("Enter the Center Point (e.g., 150,150): ")
    radius_str = input("Enter Radius: ")
    try:
      center = tuple(map(int, center_str.split(',')))
      radius = int(radius_str)
      color = (0,255,0)
      print("You want to fill the circle: ")
      choice = input("Enter yes or no: ")
      if choice =="yes":
        thickness = -1
      else:
        thickness = 2
      cv2.circle(image, center, radius, color, thickness)
      cv2.imshow("window_image",image)
      cv2.waitKey(0)
      cv2.destroyAllWindows()
      print("Do you want to save file!!:")
      choice = input("Enter yes or no: ")
      if choice == "yes":
        cv2.imwrite("output.jpg", image)
        print("Image saved successfully!!")
      else:
        continue
    except ValueError:
      print("Invalid input for center or radius. Please enter numbers separated by a comma for the center.")
  elif selection == 2:
    pt1_str = input("Enter the first point (e.g., 50,50): ")
    pt2_str = input("Enter the second point (e.g., 200,200): ")
    try:
      pt1 = tuple(map(int, pt1_str.split(',')))
      pt2 = tuple(map(int, pt2_str.split(',')))
      color = (0,255,0)
      thickness = 2
      cv2.line(image, pt1, pt2, color, thickness)
      cv2.imshow("window_image",image)
      cv2.waitKey(0)
      cv2.destroyAllWindows()
      print("Do you want to save file!!:")
      choice = input("Enter yes or no: ")
      if choice == "yes":
        cv2.imwrite("output.jpg", image)
        print("Image saved successfully!!")
      else:
        continue
    except ValueError:
      print("Invalid input for points. Please enter numbers separated by a comma.")
  elif selection == 3:
    pt1_str = input("Enter the first point (e.g., 50,50): ")
    pt2_str = input("Enter the second point (e.g., 200,200): ")
    try:
      pt1 = tuple(map(int, pt1_str.split(',')))
      pt2 = tuple(map(int, pt2_str.split(',')))
      color = (0,255,0)
      thickness =2
      cv2.rectangle(image, pt1, pt2, color, thickness)
      cv2.imshow("window_image",image)
      cv2.waitKey(0)
      cv2.destroyAllWindows()
      print("Do you want to save file!!:")
      choice = input("Enter yes or no: ")
      if choice == "yes":
        cv2.imwrite("output.jpg", image)
        print("Image saved successfully!!")
      else:
        continue
    except ValueError:
      print("Invalid input for points. Please enter numbers separated by a comma.")
  else:
    text = input("Enter the text: ")
    org_str = input("Enter the origin point for the text (e.g., 50,50):")
    try:
      org = tuple(map(int, org_str.split(',')))
      font = cv2.FONT_HERSHEY_SIMPLEX
      fontscale = 1.0
      color = (0,255,0)
      thickness = 2
      cv2.putText(image, text, org, font, fontscale, color, thickness)
      cv2.imshow("window_image",image)
      cv2.waitKey(0)
      cv2.destroyAllWindows()
      print("Do you want to save file!!:")
      choice = input("Enter yes or no: ")
      if choice == "yes":
        cv2.imwrite("output.jpg", image)
        print("Image saved successfully!!")
      else:
        continue
    except ValueError:
      print("Invalid input for origin point. Please enter numbers separated by a comma.")