import cv2
cam = cv2.VideoCapture(0)

print("Press S to save your face")
print("Press Q to quit")

while True:
    ret, frame = cam.read()
    if not ret:
        continue

    cv2.imshow("Register face", frame)

    key = cv2.waitKey(1)

    if key == ord('S'):
        cv2.imwrite("my_face.jpg", frame)
        print("Face saved successfully")
        break

    if key == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()