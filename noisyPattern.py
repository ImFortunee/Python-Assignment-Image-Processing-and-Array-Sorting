import numpy as np
import random
import matplotlib.pyplot as plt
class noisyPattern:
  def __init__(self): 
    self.image=np.full([80,80],255) 
    self.setLines()

    
  def setLines(self):
    self.image[:,0:16]=0
    self.image[:,32:48]=0
    self.image[:,64:80]=0
    plt.imsave('lines.png', self.image, cmap=plt.cm.gray)

  
  def addNoise(self):
    noise=0.05
    for i in range (0,self.image.shape[0]):
          for j in range(0,self.image.shape[1]):
            if(noise > random.random()):
              self.image[i,j]=255
          plt.imsave('noisy_pattern.png', self.image, cmap=plt.cm.gray)


  def removeNoise(self):
  
  #checks horizontally, vertically and diagonally for white squares/noise 
    def surroundings(x,y):
      whitesquare = 0
      if self.image[x,y+1]==255:
        whitesquare = whitesquare + 1 
      if self.image[x,y-1]==255:
        whitesquare = whitesquare + 1 
      if self.image[x+1,y]==255:
        whitesquare = whitesquare + 1
      if self.image[x-1,y]==255:
        whitesquare = whitesquare + 1
      if self.image[x+1,y+1]==255:
        whitesquare = whitesquare + 1
      if self.image[x-1,y-1]==255:
        whitesquare = whitesquare + 1
      if self.image[x-1,y+1]==255:
        whitesquare = whitesquare + 1
      if self.image[x+1,y-1]==255:
       whitesquare = whitesquare + 1
      return whitesquare
      
    for y in range(1,79):
      for x in range(1,79):
        whitesquare = surroundings(x,y)
        if whitesquare > 4:
          self.image[x,y] = 255
        else:
          self.image[x,y] = 0
    plt.imsave('noise_removed.png', self.image, cmap=plt.cm.gray)
  def filter1(self):

    def avgsurroundings(x,y):
      total = self.image[x,y+1]+self.image[x,y-1]+self.image[x+1,y]+self.image[x-1,y]+self.image[x-1,y]+self.image[x+1,y+1]+self.image[x+1,y-1]+self.image[x-1,y+1]+self.image[x-1,y-1]
      avg = total/8
      return avg

    for y in range(1,79):
      for x in range(1,79):
        self.image[x,y]= avgsurroundings(x,y)

    plt.imsave('pattern_filt.png', self.image, cmap=plt.cm.gray)


def main():
  image = noisyPattern()
  image.addNoise()
  image.removeNoise()
  image.filter1()
  main()