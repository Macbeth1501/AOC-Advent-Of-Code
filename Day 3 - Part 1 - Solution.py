"""
Hmmmm interesting prblm
basically we have to calculate the total number of squares that can be formed based on the given input.
Lets take an example

# . # . #
. . . . .
# . # . #
. . . . .
# . # . #

if we map the coordiniates of this point

0,0   0,1   0,2   0,3 
1,0   1,1   1,2   1,3
2,0   2,1   2,2   2,3
3,0   3,1   3,2   3,3

now notice for a square all sides are equal that is separated by a gap of x 

lets take the first square
o,0 0,2
2,0 2,2

see the dist between all the points is x = 2

se we can build a aproach starrt from point p1. the next point will be p2 at dist x.
no to check if a square is formed go down x and then go left x. at both these positions there should be a point. if there is you have a square
then from p1 find next point on right that is p3 check again.
do this from p1 to all the points in same roe
after all the points from p1 are checked. jump to p2 and repeat the process again
we wont visit every point each time
only all the point to the right of the current point


Step 1 pass the input create a 2d map (will represent tree/ # as 1 and no tree/. as 0)

"""
from typing import TextIO

inp_addr = "Day 3 - Input.txt"
#inp_addr = "SampleInput.txt"
total_sq_count = 0

# Function to parse the input
def parse_input(inp_addr : str) -> list:
    with open(inp_addr, "r") as file:
        content = []

        for line in file:
            line = line.strip()
            if line:
                content.append(line)
       
        return content

# Function to cover tree from # . to 1 and 0
def create_tree_map(inp: list) -> list:
    tree_map = []

    for line in inp:
        row = []

        for char in line:
            if char == '#':
                row.append(1)
            else :
                row.append(0)

        tree_map.append(row)
    print("\nTree Map Initilialized ")
    return tree_map

# Itterate over each tree
def iterate_over_trees( tree_map : list ):
    for row in range( len(tree_map) ):
        for tree in range( len(tree_map[0]) ):
            if tree_map[row][tree]:
                find_next_tree(row,tree)

# find the next tree (only in same row )
def find_next_tree ( row : int, tree : int ) :
    i = row 
    print(f"\nThe current tree is at : ({row}, {tree})")
    # Find trees in same row
    j = tree + 1
    while j < len(tree_map[0]):
        if tree_map[i][j]:
            print(f"Next tree at ({i},{j})")
            d = j - tree 
            print(f"The dist between curent and next tree is {d}")
            check_if_sq(row, tree, d)
        j += 1

# Check if a sqaured is formed
def check_if_sq(row : int, tree : int, d : int) :
    global total_sq_count 
    # Coordinates of 4 points
    P1 = [row, tree] # Orginal Point
    P2 = [row, tree + d] # Point ahead of P1 in Same row
    P3 = [row + d, tree] # Point directly below P1 in same Col
    P4 = [row + d, tree + d] # Point diagonally below P1

    # Now if a sq exist then these 4 points should exist

    if row + d >= len(tree_map) or tree + d >= len(tree_map[0]) :
        print("No valid square is formed")  
    elif tree_map[P3[0]][P3[1]] and tree_map[P4[0]][P4[1]] :
        print(f"Valid square is formed by the points ({P3[0]}, {P3[1]}) and ({P4[0]}, {P4[1]})")
        total_sq_count += 1
    else :
        print("No valid square is formed")

    



    
    

if __name__ == "__main__":
    inp = parse_input(inp_addr)
    print(inp)

    tree_map = create_tree_map(inp)


    for row in tree_map:
        print(''.join(map(str, row)))

    iterate_over_trees(tree_map)

    print(f"Total number of valid squares found is : {total_sq_count}")



