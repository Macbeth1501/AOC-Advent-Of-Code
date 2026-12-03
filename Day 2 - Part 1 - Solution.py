""" 

Here is my ideation for this problems:
this pattern repeats it self roygbvroygbvro.....
we can assign each letter a number

R   1
O   2
Y   3
G   4
B   5
V   6

now if currentt pos == target pos then steps + 6 as it repeats after 6 steps
E.g from r to next r

if current pos < target pos, then steps = target pos - current pos
E.g from orange to blue  curr = orange(2) and target = blue(5) steps = 3

if curr > target steps = target pos + (6 - curr pos)
E.g from violet(6) to blue(5)  steps = 5 + (6-6)

"""

# Approach 1: State Machine / Modular Arithmetic Simulation:
# Time Complexity : O(N)
# Space Complexity : O(1)

# Assign each color a number
char_map = {
    "r" : 1,
    "o" : 2,
    "y" : 3,
    "g" : 4,
    "b" : 5,
    "v" : 6
}



#Initiliaze starting clr as 'r' 
curr_clr = "r"
nxt_clr = ""

def iterate_over_inp( curr_clr : str) -> int:
    #Loop through the input, extract each char and set it as the target/next clr
    #Initialize the steps counter
    total_steps = 0 
    with open("Day 2 - Input.txt", 'r') as file :
        for line in file :
            line = line.strip()
            for char in line :
                nxt_clr = char
                steps = calculate_score(curr_clr, nxt_clr)
                #Update total steps
                total_steps += steps
                # Shift to next clr
                curr_clr = nxt_clr
    file.close()
                
    return total_steps

def calculate_score( curr_clr : str , nxt_clr : str) -> int:
    # Case I : nxt color == current color , move 6 units
    if ( char_map[curr_clr] == char_map[nxt_clr] ) :
         return(6)
    
    # Case II : nxt color > current color , move nxt_clr - curr_clr
    elif ( char_map[curr_clr] < char_map[nxt_clr] ) :
        return( char_map[nxt_clr] - char_map[curr_clr] )
    
    # Case III : nxt color < current color , move target clr + (6 - curr clr)
    elif ( char_map[curr_clr] > char_map[nxt_clr] ) :
        return( char_map[nxt_clr] + ( 6 - char_map[curr_clr] ) )
    
        
            
if __name__ == "__main__" :
    print( iterate_over_inp(curr_clr) )

"""
Optimization :
instead of dict , use 0 based indexing
steps = ((target - current - 1) % 6) + 1
"""