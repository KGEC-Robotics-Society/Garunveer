import numpy as np
import cv2
from matplotlib import pyplot as plt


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

def showDisparity(block_size = 5):
    stereo = cv2.stereoBM_create(numDisparities =32, blockSize = block_size)

    disparity = stereo.compute(grayimgLeft, grayimgRight)
    min = disparity.min()
    max = disparity.max()

    print("min_disparity value", min, " max disparity value", max)
    normalised_disparity = np.uint8(255 * (disparity - min) / (max - min))

    return normalised_disparity

result = showDisparity(block_size= 5)
plt.imshow(result )
plt.show()
plt.imsave("depthmap.png", result)
