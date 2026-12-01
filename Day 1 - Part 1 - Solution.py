"""The first approach that comes to my mind is to create a fixed array of size 1000 (As i noticed input range is 1 -1000) and initialize all elements to 0.
Then for each input increase the value at that index by 1. Finally we can interate through the whole array and find the top 3 values"""
# Approach Name : Frequency Array Approach
# Time Complexity : O(N) , where N is the number of input lines
# Space Complexity : O(1)


freq_array = [0] * 1000 # Create a fixed array of size 1000 and initialize all elements to 0
with open( "Day 1 - Part 1 - Input.txt", "r" ) as input: # Open the input file
    for line in input: # Iterate through each line in the input file
        line = line.strip() # Remove any leading/trailing whitespace
        freq_array[ int(line) - 1] += 1 # Increase the value at that index by 1

first_largest, second_largest, third_largest = 0, 0, 0 #Initialize the top 3 indices to 0
for i in range(1000) : # for each index check if its count is bigger than any of the 3 large values, if yes replace it
    if freq_array[i] > freq_array[first_largest] : 
        third_largest = second_largest
        second_largest = first_largest
        first_largest = i

    elif freq_array[i] > freq_array[second_largest] :
        third_largest = second_largest
        second_largest = i

    elif freq_array[i] > freq_array[third_largest] :
        third_largest = i
print( ( first_largest + 1 ) * ( second_largest + 1 ) * ( third_largest + 1 )) # return the final asnwer

