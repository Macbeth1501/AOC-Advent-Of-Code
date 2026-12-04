"""
Initialize a freq count array and count all the clrs present in the input string.
start from r, calculate the dist from it to all the other clrs present(non zero). jump to that color
iterate over that color until its coount goes zero after that jump on to the next clr.
"""
#Approach : Frequency Counting + Greedy Simulation
#Time Complexity :O(N)
#Space Complexity :O(1)


# The order in which the bot progresses
clr_order = "roygbv"
curr_clr = "r"
total_steps = 0

# Handle the input
def input_handling():
    with open("Day 2 - Input.txt") as file:
        for line in file:
            return line.strip()

# Create a freq dict and return it
def clr_freq_count(line : str) -> dict:
    clr_freq = {
        "r" : 0,
        "o" : 0,
        "y" : 0,
        "g" : 0,
        "b" : 0,
        "v" : 0
    }
    for char in line:
        clr_freq[char] += 1
    print("Dictionary of color frequencies created :")
    for k,v in clr_freq.items():
        print(f"{k} : {v}")
    print("\n")
    return clr_freq


# Function to calcualte dist between two colors
def calculate_dist( curr_clr : str , nxt_clr : str, clr_order = "roygbv" ) -> int:
    curr_pos = clr_order.find(curr_clr)
    nxt_pos = clr_order.find(nxt_clr)
    dist = ( ( nxt_pos - curr_pos -1 ) % 6) + 1
    
    return dist

# Check if the all the clrs are over
def check_dic_empty( clr_freq : dict) -> bool:
    empty = True
    for v in clr_freq.values():
        if v > 0 :
            empty = False
    if empty :
        print("Dict is empty all colors exhausted programs should terminate")
    else :
        print("Dict not empty move on to next color \n")
    return empty

# Find the next farthest point
def find_nxt_point ( clr_freq : dict, curr_clr : str) -> list:
    max_dist = 0
    nxt_clr = ""
    for clr, freq in clr_freq.items():
        curr_dist = calculate_dist(curr_clr, clr)
        if freq > 0 and  curr_dist > max_dist:
            max_dist = curr_dist
            nxt_clr = clr
    print(f"The next furthest color is {nxt_clr} with dist of {max_dist}")
    return [nxt_clr,max_dist]

# Iterate over the current clr until its over
def eliminate_same_clr (clr_freq: dict, curr_clr) -> int:
    freq_curr_clr = clr_freq[curr_clr]
    steps = freq_curr_clr * 6
    print(f"{curr_clr} has {freq_curr_clr} items remaing")
    print(f"Steps to be added : {steps}")
    return steps

    
if __name__ == "__main__" :
    inp = input_handling()
    clr_freq = clr_freq_count(inp)
    while not check_dic_empty(clr_freq) :
        print(f"Current clr is {curr_clr}\n")
        nxt_clr, nxt_clr_dist = find_nxt_point(clr_freq, curr_clr)
        print(f"Jumping to color {nxt_clr}")
        total_steps += nxt_clr_dist
        print(f"Total steps after jump : {total_steps}")
        curr_clr = nxt_clr
        clr_freq[curr_clr]-=1
        steps = eliminate_same_clr(clr_freq, curr_clr)
        total_steps += steps
        print(f"total steps after clearing {curr_clr} : {total_steps}")
        clr_freq[curr_clr] = 0
    print(total_steps)