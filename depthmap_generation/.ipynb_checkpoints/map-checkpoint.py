import numpy as np
import cv2
import matplotlib as plt
plt.use('Qt5Agg')

imgLeft = cv2.imread('../blender/Left0.png')
imgRight = cv2.imread('../blender/Right0.png')

grayimgLeft = cv2.cvtColor(imgLeft, cv2.COLOR_BGR2GRAY)
grayimgRight = cv2.cvtColor(imgRight, cv2.COLOR_BGR2GRAY)

combinedImg = np.hstack((imgLeft, imgRight))
resized_combinedImg = cv2.resize(combinedImg, (640, 480))

# cv2.imshow("bruh", combinedImg)
plt.pyplot.imshow(cv2.cvtColor(resized_combinedImg, cv2.COLOR_BGR2RGB))
plt.pyplot.title('bruh')
plt.pyplot.show()

cv2.waitKey
cv2.destroyAllWindows()