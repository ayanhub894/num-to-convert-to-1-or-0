def convert(a,arr_size):  
    ones = [] 
    zeros = [] 
    print("the original array is:", a)
    for i in a: 
        if i == 1:  
            ones.append(1) 

        else: 
            zeros.append(0) 
    array = []
    if len(ones) >= len(zeros): 
        for i in range(len(a)): 
            array.append(1) 
        print("the updated array is:", array)
        return len(zeros) 
    else:  
        for i in range(len(a)): 
            array.append(0) 
        print("the updated array is:", array)
        return len(ones)   
     
    
    
array = [1,0,1,0,1,1,0] 
arr_size = len(array) 
print("minimum conversions needed to produce an array of 1s or 0s  is:", 
      convert(array, arr_size))
