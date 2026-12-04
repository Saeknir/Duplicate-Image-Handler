import matplotlib.image as mpi
import numpy as np
import cv2
import math

#Accepts a file pertaining to an image, converts said image into grayscale, then returns that image.
def grayscaleImg(file):
    img = mpi.imread(file)
    gray_img = np.dot(img[..., :3], [0.2126, 0.7152, 0.0722])
    return gray_img

#accepts an image and a desired size in pixels, resizes and returns the resized image.
def resize(img, size):
    resized = cv2.resize(img, (size, size), interpolation=cv2.INTER_AREA)
    return resized

#Discrete Cosine Transform. Transfroms a two dimensional image into its frequency domain image.
def dct(img):
    #N corresponds to width, M to height, These were chosen to more closely remember a traditional DCT equation.
    N, M = img.shape[:2]
    result = [[0 for x in range(N)] for y in range(M)]
    for u in range(M):
            for v in range(N):
                for x in range(M):
                    for y in range(N):
                        result[u][v] += img[x, y] * math.cos(((2*x+1)*u*math.pi)/(2*N))*math.cos(((2*y+1)*v*math.pi)/(2*M))
                if (u==0) and (v==0):
                    result[u][v] = result[u][v]/math.sqrt(M*N)
                elif (u==0) or (v==0):
                    result[u][v] = (math.sqrt(2.0)*result[u][v])/math.sqrt(M*N)
                else:
                    result[u][v] = (2.0*result[u][v])/math.sqrt(M*N)
    return result

#accepts an image, returns a matrix corresponding to that image.
def imgToMatrix(img):
    return 0

img = grayscaleImg("./steve.jpg")
img = resize(img, 32)
array = dct(img)
print(array)
