#"I hereby certify that this program is solely the result of my own work and is in compliance with the Academic Integrity policy of the course syllabus and the academic integrity policy of the CS department.”
import math

class Node(object):
    
    #initialize a node with a key and a data
    def __init__(self, k, d):
        self.key = k
        self.data = d
        
    #returns a string representation of the node
    def __str__(self):
        return "(" + str(self.key) + "," + repr(self.data) + ")"

class Heap(object):
    def __init__(self, size):
        
        #set the array to hold the heap elements with none values
        self.__arr = [None] * size
        
        #set the number of elements in the heap to zero
        self.__nElems = 0
    
    #returns the amount of elements that are in the heap
    def len(self):
        return self.__nElems
    
    
    #computes the math of parent for you so you dont have to do it so many times
    def parent(self, i):
        
        parent = (i - 1) // 2
        return parent
        
    #prints out the heap
    def __str__(self):
        result = ''
        for i in range(self.__nElems):
            node = self.__arr[i]
            result += str((node.key, node.data)) + ','
        return result

    def pushDown(self, i):
        
        #if its on an even level push down minimum
        if i % 2 == 0:
            self.pushDownMin(i)
        else:
            
            #if its on an odd level push down maximum
            self.pushDownMax(i)

    
    def pushUp(self, i):
        
        #Base case: if i is the root, return
        if i == 0:
            return
        
        #Calculate the parent index
        parent = self.parent(i)        
            
        #Check if the level is even (min level) or odd (max level)
        minLevel = (int(math.log2(i + 1))) % 2 == 0
        
        parentKey = self.__arr[parent].key
        
        #If i is on a min level
        if minLevel:
            
            #If h[i] > h[parent(i)]
            if self.__arr[i].key > parentKey:
                
                #Swap h[i] and h[parent(i)]
                self.__arr[i], self.__arr[parent] = self.__arr[parent], self.__arr[i]
                
                #push up max
                self.pushUpMax(parent)
            else:
                
                #Otherwise, push up min
                self.pushUpMin(i)
            
        #If i is on a max level
        else:
            
            #If h[i] < h[parent(i)]            
            if self.__arr[i].key < parentKey:
                
                
                #Swap h[i] and h[parent(i)]
                self.__arr[i], self.__arr[parent] = self.__arr[parent], self.__arr[i]
                
                
                #Recursively push up on the parent 
                self.pushUpMin(parent)
                
            else:
                # Otherwise, push up on the max level
                self.pushUpMax(i)



    

    def pushUpMin(self, i):
       
        #get the parent and grandparent 
        parent = self.parent(i)
        grandparent = (parent - 1) // 2        
        
      
        #if i has a grandparent and if the current node is less than the grandparent
        if grandparent >= 0 and grandparent < self.__nElems:
            if self.__arr[i].key < self.__arr[grandparent].key:
                
                #swap the current node with its grandparent
                self.__arr[i], self.__arr[grandparent] = self.__arr[grandparent], self.__arr[i]
            
                #recursively call push up min
                self.pushUpMin(grandparent)
            
            
            
    def pushUpMax(self, i):
        
        #get the parent and grandparent 
        parent = self.parent(i)
        grandparent = (parent - 1) // 2
            
        
        #if i has a grandparent and if the current node is less than the grandparent 
        if grandparent >= 0 and grandparent < self.__nElems:
            if self.__arr[i].key > self.__arr[grandparent].key:
            
                #swap the current node with its grandparent
                self.__arr[i], self.__arr[grandparent] = self.__arr[grandparent], self.__arr[i]
                self.pushUpMax(grandparent)        

  
    

    def pushDownMin(self, i):
        
        if i < self.__nElems//2:
            
            #calculate the left and right children
            leftChild = 2 * i + 1
            rightChild = 2 * i + 2
            
            #find the smallest child or grandchild
            smallerChild = leftChild
            if rightChild < self.__nElems and self.__arr[rightChild].key < self.__arr[leftChild].key:
                smallerChild = rightChild
            
            #check for grandchildren 
            #find the minimum of children and grandchildren
            minGrandchild = None
            for j in range(leftChild, rightChild + 1):
                grandLeftChild = 2 * j + 1
                grandRightChild = 2 * j + 2
                if grandLeftChild < self.__nElems and (minGrandchild is None or self.__arr[grandLeftChild].key < self.__arr[minGrandchild].key):
                    minGrandchild = grandLeftChild
                if grandRightChild < self.__nElems and self.__arr[grandRightChild].key < self.__arr[minGrandchild].key:
                    minGrandchild = grandRightChild
            
            #if there is a grandchild and it is smaller than the current node
            if minGrandchild is not None and self.__arr[minGrandchild].key < self.__arr[i].key:
                smallerChild = minGrandchild
            
            #swap the current element with the smaller child or grandchild if necessary
            if self.__arr[i].key > self.__arr[smallerChild].key:
                self.__arr[i].key, self.__arr[smallerChild].key = self.__arr[smallerChild].key, self.__arr[i].key
                
                #update i to the index of the smaller child or grandchild
                i = smallerChild
                
                parent = self.parent(i)
                
                #If the smaller child or grandchild is a grandchild, check if it is larger than its parent
                if i // 2 != (smallerChild - 1) // 2 and self.__arr[i].key > self.__arr[parent].key:
                  
                    #Swap with parent if larger
                    self.__arr[i], self.__arr[parent].key = self.__arr[parent].key , self.__arr[i].key
            else:
                
                #If the current element is already in the correct place stop the loop
                i = None

    def pushDownMax(self, i):
        
        if i < self.__nElems//2:
            
            #calculate the left and right children
            leftChild = 2 * i + 1
            rightChild = 2 * i + 2
            
            #find the  the largest child or grandchild
            largerChild = leftChild
            if rightChild < self.__nElems and self.__arr[rightChild].key > self.__arr[leftChild].key:
                largerChild = rightChild
            
            #check the grandchildren 
            #Find the maximum of children and grandchildren
            maxGrandchild = None
            for j in range(leftChild, rightChild + 1):
                grandLeftChild = 2 * j + 1
                grandRightChild = 2 * j + 2
                if grandLeftChild < self.__nElems and (maxGrandchild is None or self.__arr[grandLeftChild].key > self.__arr[maxGrandchild].key):
                    maxGrandchild = grandLeftChild
                if grandRightChild < self.__nElems and self.__arr[grandRightChild].key > self.__arr[maxGrandchild].key:
                    maxGrandchild = grandRightChild
            
            #If there is a grandchild and it is larger than the current node 
            if maxGrandchild is not None and self.__arr[maxGrandchild].key > self.__arr[i].key:
                largerChild = maxGrandchild
                
            
            
            #Swap the current element with the larger child or grandchild 
            if self.__arr[i].key < self.__arr[largerChild].key:
                self.__arr[i].key, self.__arr[largerChild].key = self.__arr[largerChild].key, self.__arr[i].key
                
                # Update i to the index of the larger child or grandchild
                i = largerChild
                
                parent = self.parent(i)
                
                #if the larger child or grandchild is a grandchild, check if it is smaller than its parent
                if i // 2 != (largerChild - 1) // 2 and self.__arr[i].key < self.__arr[parent].key:
                    
                    # Swap with parent if smaller
             
                    self.__arr[i].key, self.__arr[parent].key = self.__arr[parent].key, self.__arr[i].key
            else:
                #if the current element is already in the right place stop the loop
                i = None
   

    def insert(self, k, d):
        
        #if the heap is full, there is no space for new elements
        if self.__nElems == len(self.__arr):
            return False
        
        
        #if the heap isnt full
        #create a new node with a key and data and insert it at the end of the heap
        self.__arr[self.__nElems] = Node(k, d)
        
        #push up to maintain the heap
        self.pushUp(self.__nElems)
        
        #increment the counter of elements
        self.__nElems += 1
    
        return True

    def findMinimum(self):
        
        #if there are elements in the heap
        if self.__nElems > 0:
            
            #make the the minimum node the first element in the heap
            minNode = self.__arr[0]
            
            #loop through the heap to find the node with the minimum key
            for i in range(1, self.__nElems):
                
                #Compare the keys of the nodes
                if self.__arr[i] is not None and self.__arr[i].key < minNode.key:
                    
                    #Update the minimum node if a smaller key is found
                    minNode = self.__arr[i]
            
            #Return the node with the minimum key
            return minNode
        
        #Return None if the heap is empty
        return None


    def findMaximum(self):
        
        #Return None if the heap is empty
        if self.__nElems == 0:
            return None
        
        #If there is only one element return the root node
        if self.__nElems == 1:
            
            return self.__arr[0]
        
        #get the index of the left and right child
        leftChildIndex = 1
        rightChildIndex = 2
    
        #if there is only one child
        if rightChildIndex >= self.__nElems:
            
            #return the left child
            return self.__arr[leftChildIndex]
        
        
         #compare the left and right children and and return the maximum
        else:
            

            leftChild = self.__arr[leftChildIndex]
            rightChild = self.__arr[rightChildIndex]
    
            if leftChild.key > rightChild.key:
                return leftChild
            else:
                return rightChild

            
    def removeMinimum(self):
        
        #Check if the heap is empty
        if self.__nElems == 0:
            return None
        
        #make variables for the minimum element and its index
        minKey = None
        minIndex = -1
        
        #loop over the elements of the heap to find the minimum element
        for i in range(self.__nElems):
            if minKey is None or self.__arr[i].key < minKey:
                minKey = self.__arr[i].key
                minIndex = i
        
        #Get the node with the minimum key
        minNode = self.__arr[minIndex]
        minData = minNode.data
        
        #Swap the minimum element with the last element
        self.__arr[minIndex] = self.__arr[self.__nElems - 1]
        self.__arr[self.__nElems - 1] = None
        
        #Decrement the number of elements
        self.__nElems -= 1
        
        #push down on the swapped element
        self.pushDown(minIndex)
        
        #Return the key and data of the removed minimum element
        return minKey, minData
    
        
    def removeMaximum(self):
        
        #Check if the heap is empty
        if self.__nElems == 0:
            return None
        
        #make variables for the maximum element and its index
        maxKey = None
        maxIndex = -1
        
        #loop over the elements of the heap to find the maximum element
        for i in range(self.__nElems):
            if maxKey is None or self.__arr[i].key > maxKey:
                maxKey = self.__arr[i].key
                maxIndex = i
        
        #Get the node with the maximum key
        maxNode = self.__arr[maxIndex]
        maxData = maxNode.data
        
        #Swap the maximum element with the last element
        self.__arr[maxIndex] = self.__arr[self.__nElems - 1]
        self.__arr[self.__nElems - 1] = None
        
        #Decrement the number of elements
        self.__nElems -= 1
        
        #pushing down on the swapped element
        self.pushDown(maxIndex)
        
        #Return the key and data of the removed element
        return maxKey, maxData
    
  
