import numpy as np
import sys
class processArray:
    def __init__(self, size):
        self.size=2
        self.setSize(size)
        self.numbers=np.random.random([self.size])*100   
        self.numbers=self.numbers.round(0)
    def __str__(self):
        return "Array of "+str(self.size)+" numbers"+"\n"+str(self.numbers)
    def setSize(self,size): 
        if(size>=2):
            self.size=size

    def hybridSort(self):
        swapped = True #initially set as true
        i = 0
    
        while swapped: #loop during the swap
            swapped = False #set initially to false, assumption that no swap has been done
            minimum = i
        
            for j in range(i,len(self.numbers)-1-i):
            
                if self.numbers[j]<self.numbers[minimum]:
                    minimum = j
                #indicates there is a number out of position in the array
                if self.numbers[j]>self.numbers[j+1]: 
                    tmp = self.numbers[j]
                    # number takes the position of the one after it in the array
                    self.numbers[j] = self.numbers[j+1] 
                    self.numbers[j+1]=tmp
                    swapped = True
                    print("Using Bubble Sort..." "\n",self.numbers)
   
            tmp = self.numbers[i]
            self.numbers[i]=self.numbers[minimum]
            self.numbers[minimum] = tmp
            print("Using Selection Sort...""\n", self.numbers)
            
        else:
          print("Sorted Array:", self.numbers)
          sys.exit()
            
  

def main():
  data = processArray(3) #Here include the size.
  data.numbers = [-1,-2,-2,-3,-4,-8,-7]
  print(data.__str__())
  print(data.hybridSort())
    

main()