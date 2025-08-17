#import cv2
#import numpy as np

#image1 = cv2.imread('input1.png')
#image2 = cv2.imread('input2.png')

#weightedSum = cv2.addWeighted (image1, 0.5, image2, 0.4, 1.5) 
#weightedSum1 = cv2.addWeighted (image1, 0.5, image2, 0.4, 0)
#sub = cv2.subtract (weightedSum, image2)
#cv2.imshow("Input1",image1)
#cv2.imshow("Input2",image2)
#cv2.imshow("Weighted Image bright", weightedSum)
#cv2.imshow('Weighted Image dull', weightedSum1)
#cv2.imshow("Subtracted", sub)
#cv2.waitKey(0)
#cv2.destroyAllWindows()


#import cv2
#img = cv2.imread("cake.jpg",1)
#cv2.imshow("Original Image", img)
# The order of dimensions is (WIDTH, HEIGHT) 
#resized = cv2.resize(img, (500,250)) 
#cv2.imshow("resized Image", resized)
#cv2.waitKey(0)
#cv2.destroyAllWindows()


#import cv2
#import numpy as np

#image = cv2.imread("cake.jpg", 1)

#kernel = np.ones((10, 10), np.uint8)

#image1 = cv2.erode (image, kernel) 
#cv2.imshow("Image", image)
#cv2.imshow("Eroded Image", image1)
#cv2.waitKey(0)
#cv2.destroyAllWindows()


import cv2

image = cv2.imread("cake.jpg")
cv2.imshow('Original Image', image)
cv2.waitKey(0)

# # Gaussian Blur - used mostly in machine learning preprocessing steps
Gaussian = cv2.GaussianBlur (image, (15, 15), 0)
cv2.imshow('Gaussian Blurring', Gaussian)
cv2.waitKey(0)

# Median Elur - used in digital processing preserves edges but removes noise 
median = cv2.medianBlur (image, 15)
cv2.imshow('Median Blurring', median)
cv2.waitKey(0)

# # Bilateral Blur only sharp edges are preserved here
bilateral = cv2.bilateralFilter(image, 9, 75, 75)
cv2.imshow('Bilateral Blurring', bilateral)
cv2.waitKey(0)
cv2.destroyAllWindows()


import cv2

img = cv2.imread("cake.jpg")

borderedImage = cv2.copyMakeBorder (img, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value=1)
cv2.imshow("Bordered Image", borderedImage)
cv2.waitKey(0)
cv2.destroyAllWindows()


import cv2

img = cv2.imread("cake.jpg")

borderedImage = cv2.copyMakeBorder (img, 10, 10, 10, 10, cv2.BORDER_REFLECT, value = 1)
cv2.imshow("Bordered Image", borderedImage)
cv2.waitKey(0)
cv2.destroyAllWindows()
