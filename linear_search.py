def linear_search(numbers, target):
    """
    Return the index position of the targe else return None
    """
    for i in range (0,len(numbers)):
        if numbers[i]==target:
            return i
    return None
    
def verify(i):
    if i is not None:
        print(f"Target value found at {i}")
    else:
        print("Target value not found")

numbers= [23,4,5,6,88,98,0]
target= 98
i=linear_search(numbers, target)
verify(i)