import matplotlib.image as mpi
import numpy as np
import cv2
import math

#Accepts a file pertaining to an image, converts said image into grayscale, then returns that image.
def grayscaleImg(file):
    img = cv2.imread(file)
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
    result = np.empty((N, M))
    for u in range(M):
            for v in range(N):
                for x in range(M):
                    for y in range(N):
                        #main formula of the DCT
                        result[u][v] += img[x, y] * math.cos(((2*x+1)*u*math.pi)/(2*N))*math.cos(((2*y+1)*v*math.pi)/(2*M))
                #Compute the tua of the DCT
                if (u==0) and (v==0):
                    result[u][v] = result[u][v]/math.sqrt(M*N)
                elif (u==0) or (v==0):
                    result[u][v] = (math.sqrt(2.0)*result[u][v])/math.sqrt(M*N)
                else:
                    result[u][v] = (2.0*result[u][v])/math.sqrt(M*N)
    return result

#accepts a matrix(should be the result from a DCT) and creates a bit string for use as a hash. requires at least a 8x8 matrix.
def matrixToHash(matrix):
    if any(dimension < 8 for dimension in matrix.shape):
        #returns -1 signifying an invalid matrix dimension
        return -1
    #By making an eight by eight matrix, we discard the finer details of the image.
    subMatrix = matrix[:8, :8]
    median = np.median(subMatrix)
    hashNumber = 0
    count = 0
    for element in np.nditer(subMatrix):
        if element > median:
            hashNumber += 10**count
        count += 1
    return hashNumber

img = grayscaleImg("./image.jpg")
img2 = grayscaleImg("./image2.jpg")
img = resize(img, 32)
img2 = resize(img2, 32)
array = dct(img)
array2 = dct(img2)
hash1 = matrixToHash(img)
hash2 = matrixToHash(img2)
if (hash1 == hash2):
    print("dupe")
