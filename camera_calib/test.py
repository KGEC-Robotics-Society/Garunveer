import cv2

camera = cv2.VideoCapture(0)
while(camera.isOpened):
    ret, frame = camera.read()
    cv2.imshow("frame", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
if (camera.isOpened()) == False:
    print ("camera feed is not working")
    exit()
