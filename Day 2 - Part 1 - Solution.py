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

# Assign each color a number
char_map = {
    "r" : 1,
    "o" : 2,
    "y" : 3,
    "g" : 4,
    "b" : 5,
    "v" : 6
}

#Initialize the steps counter
total_steps = 0 

#Initiliaze starting clr as 'r' 
curr_clr = "r"
nxt_clr = ""

#Loop through the input, extract each char and set it as the target/next clr
with open("Day 2 - Input.txt", 'r') as file :
    for line in file :
        line = line.strip()
        for char in line :

            nxt_clr = char
            steps = 0

            # Case I : nxt color == current color , move 6 units
            if ( char_map[curr_clr] == char_map[nxt_clr] ) :
                steps = 6

            # Case II : nxt color > current color , move nxt_clr - curr_clr
            elif ( char_map[curr_clr] < char_map[nxt_clr] ) :
                steps = char_map[nxt_clr] - char_map[curr_clr]

            # Case III : nxt color < current color , move target clr + (6 - curr clr)
            elif ( char_map[curr_clr] > char_map[nxt_clr] ) :
                steps = char_map[nxt_clr] + ( 6 - char_map[curr_clr] )

            print(f"Current color is: {curr_clr}")
            print(f"Next color is: {nxt_clr}")
            print(f"Steps to be travelled: {steps}")

            #Update total steps
            total_steps += steps
            # Shift to next clr
            curr_clr = nxt_clr
    file.close()
print(total_steps)