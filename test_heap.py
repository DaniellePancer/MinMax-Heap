import pytest
import random 
from heap import Heap  

class FakeMinMaxHeap:
    def __init__(self, size):
        
        #create list to act as a fake heap
        self.data = []

    def insert(self, key, data):
        
        #insert a key and data pair into the list
        self.data.append((key, data))
        
        #sort the data to easily find the minimum and maximum
        self.data.sort()

    def removeMinimum(self):
        if self.data:
            
            #Get the minimum element (the first number in the list)
            minElement = self.data[0]
            
            #Delete the first number
            del self.data[0]
            
            #Return the removed minimum element
            return minElement
        return None


    def removeMaximum(self):
        if self.data:
            
            #Get the maximum element (the last number in the list)
            maxElement = self.data[-1]
            
            #Delete the last number
            del self.data[-1]
            
            #Return the removed maximum element
            return maxElement
        return None


    def findMinimum(self):
        
        #if there is an element in the sorted list  list 
        if self.data:
            
            #return the first elemnt 
            return self.data[0] 
        
        #otherwise return None
        return None

    def findMaximum(self):
        
        #if there is an element 
        if self.data:
            
            #return the last element (the maximum)
            return self.data[-1]
        
        #otherwise return none 
        return None


    def Length(self):
        
            #Calculate and print out the length of the list for comparison
            return  len(self.data)

#conducts a torture test for insert     
def test_insert_torture():
    #create a real and fake heap
    real = Heap(100)  
    fake =  FakeMinMaxHeap(100)  
    
    
    for i in range(1, 100): 
       
        #Generate a random key and data
        key = random.randint(1, 1000)
        data = "data" + str(key)
        
        #Insert them into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)

        
    #ensure it was successful by checking if the length of the real and fake heap match
    assert real.len() == fake.Length()
    
#conducts a torture test for remove minimum   
def test_removeMin_torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(100)  
    for i in range(1, 100):
        key = random.randint(1, 1000)
        data = "data" + str(key)
        
     
        real.insert(key, data)
        fake.insert(key, data)  
        
        
        assert real.removeMinimum() == fake.removeMinimum() 
        
    assert real.len() == fake.Length()
    

    
#conducts a torture test for find minimum   
def test_findMin_torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(100)  
    for i in range(1, 100):
        key = random.randint(1, 1000)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.findMinimum().key == fake.findMinimum()[0]
    assert real.len() == fake.Length()
    
#conducts a torture test for find maximum    
def test_findMax_torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(100)  
    for i in range(1, 100):
        key = random.randint(1, 1000)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.findMaximum().key == fake.findMaximum()[0]
    assert real.len() == fake.Length()

        
#conducts a torture test for remove maximum     
def test_removeMax_torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(100)  
    for i in range(1, 100):
        key = random.randint(1, 1000)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.removeMaximum() == fake.removeMaximum()   
    assert real.len() == fake.Length()
    
#conducts a big torture test for insert     
def test_insert_big_torture():
    #create a real and fake heap
    real = Heap(1000)  
    fake =  FakeMinMaxHeap(1000)  
    
    
    for i in range(1, 1000): 
       
        #Generate a random key and data
        key = random.randint(1, 10000)
        data = "data" + str(key)
        
        #Insert them into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)

        
    #ensure it was successful by checking if the length of the real and fake heap match
    assert real.len() == fake.Length()  
    
    
    
    
#conducts a big torture test for remove minimum   
def test_removeMin_big_torture():
    real = Heap(1000)  
    fake = FakeMinMaxHeap(1000)  
    for i in range(1, 1000):
        key = random.randint(1, 1000)
        data = "data" + str(key)
        
     
        real.insert(key, data)
        fake.insert(key, data)  
        
        
        assert real.removeMinimum() == fake.removeMinimum() 
        
    assert real.len() == fake.Length()
    

    
#conducts a big torture test for find minimum   
def test_findMin_big_torture():
    real = Heap(1000)  
    fake = FakeMinMaxHeap(1000)  
    for i in range(1, 1000):
        key = random.randint(1, 10000)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.findMinimum().key == fake.findMinimum()[0]
    assert real.len() == fake.Length()
    
#conducts a big torture test for find maximum    
def test_findMax__big_torture():
    real = Heap(1000)  
    fake = FakeMinMaxHeap(1000)  
    for i in range(1, 1000):
        key = random.randint(1, 10000)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.findMaximum().key == fake.findMaximum()[0]
    assert real.len() == fake.Length()

        
#conducts a big torture test for remove maximum     
def test_removeMax_big_torture():
    real = Heap(1000)  
    fake = FakeMinMaxHeap(1000)  
    for i in range(1, 1000):
        key = random.randint(1, 10000)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.removeMaximum() == fake.removeMaximum()   
    assert real.len() == fake.Length()

    
#conducts a small torutre test for insert
def test_insert_small__torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(100)  
    
    for i in range(1, 10):
        
       
        key = random.randint(1, 100)
        data = "data" + str(key)
        
        real.insert(key, data)
        fake.insert(key, data)

        
    assert real.len() == fake.Length()
    
    
    
#conducts a small torure test for remove minimum  
def test_removeMin_small_torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(100)  
    for i in range(1, 10):
        key = random.randint(1, 100)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        
        assert real.removeMinimum() == fake.removeMinimum()  
        
    
    assert real.len() == fake.Length()
    
    

#conducts a small torture test for find minimum    
def test_findMin_small_torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(100)  
    for i in range(1, 10):
        key = random.randint(1, 100)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.findMinimum().key == fake.findMinimum()[0]
    assert real.len() == fake.Length()
    
#conducts a small torture test for find maximum    
def test_findMax_small_torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(10)
    
    for i in range(1, 10):
        key = random.randint(1, 100)
        data = "data" + str(key)
        
        # Insert into both the real heap and fake heap
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.findMaximum().key == fake.findMaximum()[0]
    assert real.len() == fake.Length()

        
#conducts a small torture test for remove maximum        
def test_removeMax_small_torture():
    real = Heap(100)  
    fake = FakeMinMaxHeap(100)  
    
    for i in range(1, 10):
        
        key = random.randint(1, 100)
        data = "data" + str(key)
        
        real.insert(key, data)
        fake.insert(key, data)  
        
        assert real.removeMaximum() == fake.removeMaximum()  
        
        
    assert real.len() == fake.Length()

    


#checks remove maximum for an empty heap    
def test__removeMax_empty():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
   
    assert real.removeMaximum() == fake.removeMaximum()

    
    assert real.len() == fake.Length()
    
    
    
#checks remove minimum for an empty heap
def test__removeMin_empty():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)   
    
    assert real.removeMinimum() == fake.removeMinimum()
    
    
    assert real.len() == fake.Length()
    
  

#checks find minimum for an empty heap
def test__findMin_empty():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)   
    
    assert real.findMinimum() == fake.findMinimum()
    
    
    assert real.len() == fake.Length()
    
  


#checks find maximum for an empty heap
def test__findMax_empty():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
   
    assert real.findMaximum() == fake.findMaximum()


    
    assert real.len() == fake.Length()
    
    
        
#checks remove maximum when there is one key
def test__removeMax_one():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
    real.insert(4, 'd')
    fake.insert(4, 'd')
    
  
    real_max = real.removeMaximum()
    fake_max = fake.removeMaximum()
    
    assert real_max ==   fake_max
    
    
    assert real.len() == fake.Length()
    
    
#checks remove minimum when there is one key    
def test__removeMin_one():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
    real.insert(4, 'd')
    fake.insert(4, 'd')
   
    assert real.removeMinimum() == fake.removeMinimum()    
    
    assert real.len() == fake.Length()
        
#checks find minimum when there is one key
def test__findMin_one():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
    real.insert(4, 'd')
    fake.insert(4, 'd')
   
    assert real.findMinimum().key == fake.findMinimum()[0]
    
       
    
    assert real.len() == fake.Length()

#checks find maximum when there is one key   
def test__findMax_one():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
    real.insert(4, 'd')
    fake.insert(4, 'd')
   
    assert real.findMaximum().key == fake.findMaximum()[0]
    
   
    
    assert real.len() == fake.Length()

#checks remove maximum when there are duplicate keys
def test__removeMax_duplicateKeys():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
    real.insert(4, 'd')
    fake.insert(4, 'd')   
    real.insert(7, 'd1')
    fake.insert(7, 'd1') 
    real.insert(6, 'd2')
    fake.insert(6, 'd2')     
    real.insert(4, 'd3')
    fake.insert(4, 'd3')  
    real.insert(11, 'd4')
    fake.insert(11, 'd4')    
    real.insert(16, 'd5')
    fake.insert(16, 'd5')    
      
    assert real.removeMaximum() == fake.removeMaximum()
    
    
    assert real.len() == fake.Length()

#checks remove minimum when there are duplicate keys 
def test__removeMin_duplicateKeys():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
    real.insert(4, 'd')
    fake.insert(4, 'd')   
    real.insert(7, 'd1')
    fake.insert(7, 'd1') 
    real.insert(4, 'd2')
    fake.insert(4, 'd2')  
    real.insert(11, 'd3')
    fake.insert(11, 'd3')    
    real.insert(16, 'd4')
    fake.insert(16, 'd4')
    real.insert(7, 'd5')
    fake.insert(7, 'd5') 
    
    
    assert real.removeMinimum() == fake.removeMinimum()
    
    
    assert real.len() == fake.Length()
    
    
    
#checks find minimum when there are duplicate keys
def test__findMin_duplicateKeys():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
    real.insert(4, 'd')
    fake.insert(4, 'd')   
    real.insert(7, 'd1')
    fake.insert(7, 'd1') 
    real.insert(4, 'd2')
    fake.insert(4, 'd2')  
    real.insert(11, 'd3')
    fake.insert(11, 'd3')    
    real.insert(16, 'd4')
    fake.insert(16, 'd4')
    real.insert(7, 'd5')
    fake.insert(7, 'd5')     
      
    assert real.findMinimum().key == fake.findMinimum()[0]
    
    
    
    assert real.len() == fake.Length()


#checks find maximum when there are duplicate keys
def test__findMax_duplicateKeys():
    real = Heap(100)
    fake = FakeMinMaxHeap(100)
    
    real.insert(4, 'd')
    fake.insert(4, 'd')   
    real.insert(7, 'd1')
    fake.insert(7, 'd1') 
    real.insert(6, 'd2')
    fake.insert(6, 'd2')     
    real.insert(4, 'd3')
    fake.insert(4, 'd3')  
    real.insert(11, 'd4')
    fake.insert(11, 'd4')    
    real.insert(16, 'd5')
    fake.insert(16, 'd5')    
      
    assert real.findMaximum().key == fake.findMaximum()[0]
    
    
    assert real.len() == fake.Length()


             


if __name__ == "__main__":
    pytest.main(["-v", "-s", "test_heap.py"])
    
    
