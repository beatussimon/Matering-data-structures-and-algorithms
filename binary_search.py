def binary_search(numbers, target, start, end):
    midpoint= (start+end)//2
    #Using recursion

    if(start>end):
        return None
    
    if(numbers[midpoint]==target):
         return midpoint

    elif(numbers[midpoint] < target):
        return binary_search(numbers, target, midpoint+1, end)
    
    elif(numbers[midpoint] > target):
        return binary_search(numbers, target, start, midpoint-1)
    
    else:
        return None

    # while(start<=end):
    #     midpoint= (start+end)//2

    #     if numbers[midpoint]==target:
    #         return midpoint
    #     elif(target < numbers[midpoint]):
    #         end=midpoint-1
    #     elif(target>numbers[midpoint]):
    #         start= midpoint+1
    #     else:
    #         return None

def verify(i):
    if i is not None:
        print(f"Target value found at {i}")
    else:
        print("Target value not found")

numbers= [1,2,4,6,7,9,22,77,99]
target= 6
i= binary_search(numbers, target, 0, len(numbers) - 1)
verify(i)