
def recursive_sum(numbers,stop):
    ''' This function takes a list of numbers and a stopping index as input and 
        returns the sum of the numbers from index 0 to the stopping index using 
        recursion.
    '''
    # Base case: if stop is 0, return the first element of the list
    if stop == 0:
        return numbers[0]
    # Recursive case: return the current element and call the function again with one index less
    else:
        return numbers[stop] + recursive_sum(numbers,stop-1)

# Test case ONE - Should return 25
numbers = [1,4,5,3,12,16]
print(f"The sum of {numbers} to the 4 index is: {str(recursive_sum(numbers,4))}")

# Test case TWO - Should return 7
numbers = [4,3,1,5]
print(f"The sum of {numbers} to the 1 index is: {str(recursive_sum(numbers,1))}")