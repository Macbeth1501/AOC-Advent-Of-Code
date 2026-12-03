"""The first approach that comes to my mind is to create a fixed array of size 1000 (As i noticed input range is 1 -1000) and initialize all elements to 0.
Then for each input increase the value at that index by 1. Finally we can interate through the whole array and find the top 3 values"""

# Approach Name : Frequency Array Approach
# Time Complexity : O(N) , where N is the number of input lines
# Space Complexity : O(1)


INPUT_FILE = "Day 1 - Input.txt"
MAX_VALUE = 1000

def build_frequency_array ( filename: str, size: int = MAX_VALUE ) -> list[int]:
    """Read numbers from file and return a frequency array (1-indexed conceptually)."""
    freq_array = [0] * size 
    with open( filename, "r" ) as f: 
        for line in f: 
            number  = int(line.strip()) 
            freq_array[ number - 1] += 1 
    return freq_array

# Part 1 Starts here

def find_top_three_indices( freq: list[int]) -> tuple[int, int, int]:
    """
    Return the indices of the three highest frequencies.
    In case of ties, the smaller index is preferred (stable left-to-right).
    """
    first = second = third = 0

    for i in range(len(freq)):
        if freq[i] > freq[first]:
            third = second
            second = first
            first = i
        elif freq[i] > freq[second]:
            third = second
            second = i
        elif freq[i] > freq[third]:
            third = i

    return first, second, third


def product_of_top_three(filename: str = INPUT_FILE) -> int:
    """Main orchestration: build frequencies → find top 3 → return product."""
    freq = build_frequency_array(filename)
    first, second, third = find_top_three_indices(freq)

    # Convert back to 1-based numbers
    return (first + 1) * (second + 1) * (third + 1)

# Part 2 Starts Here

def find_bottom_three_indices( freq: list[int]) -> tuple[int, int, int]:
    """
    Return the indices of the three lowest frequencies.
    In case of ties, the smaller index is preferred (stable left-to-right).
    """
    first = second = third = -1

    for i in range(len(freq)):
        if freq[i] > 0:
            if first == -1 or freq[i] < freq[first]:
                third = second
                second = first
                first = i
            elif second == -1 or freq[i] < freq[second]:
                third = second
                second = i
            elif third == -1 or freq[i] < freq[third]:
                third = i

    return first, second, third

def product_of_bottom_three(filename: str = INPUT_FILE) -> int:
    """Main orchestration: build frequencies → find bottom 3 → return product."""
    freq = build_frequency_array(filename)
    first, second, third = find_bottom_three_indices(freq)

    # Convert back to 1-based numbers
    return (first + 1) * (second + 1) * (third + 1)


"""
Another Approach that we can use is to create a hashmap / dict to track freq of all the elements and then find the top 3 largest and smallest
"""
# Approach Name : Hash Map Frequency Counting
# Time Complexity : O(N) , where N is the number of input lines
# Space Complexity : O(U), U is the distinct number of keys which in our case is constant

def build_dict(filename: str, size: int = MAX_VALUE ) -> dict[int,int]:
    """Read numbers from file and return a dictioanary where key = number, value = its frequency"""
    store = {}
    with open(filename, 'r') as f:
        for line in f:
            number = int(line.strip())
            store[number] = store.get(number, 0) + 1
    return store


def find_top_three_indices_dict( freq: dict[int,int]) -> tuple[int, int, int]:
    """
    Return the indices of the three highest frequencies.
    In case of ties, the smaller index is preferred (stable left-to-right).
    """
    first = second = third = None

    for key, value in freq.items():
        if first == None or (value, key) > ( freq[first] , first ) :
            third = second
            second = first
            first = key
        elif second == None or (value, key) > ( freq[second], second ) :
            third = second
            second = key
        elif third == None or (value, key) > ( freq[third], third  ) :
                    third = key

    return first, second, third

def find_bottom_three_indices_dict( freq: dict[int,int]) -> tuple[int, int, int]:
    """
    Return the indices of the three lowest frequencies.
    In case of ties, the smaller index is preferred (stable left-to-right).
    """
    first = second = third = None

    for key, value in freq.items():
        if first == None or  (value, key) < ( freq[first] , first ) :
            third = second
            second = first
            first = key
        elif second == None or (value, key) < ( freq[second], second )  :
            third = second
            second = key
        elif third == None or (value, key) < ( freq[third], third  ) :
                    third = key

    return first, second, third

def product_of_top_three_dict(filename: str = INPUT_FILE) -> int:
    """Main orchestration: build dict → find top 3 → return product."""
    freq = build_dict(filename)
    first, second, third = find_top_three_indices_dict(freq)

    
    return first  * second  * third 

def product_of_bottom_three_dict(filename: str = INPUT_FILE) -> int:
    """Main orchestration: build dict → find bottom 3 → return product."""
    freq = build_dict(filename)
    first, second, third = find_bottom_three_indices_dict(freq)

    
    return first  * second  * third

if __name__ == "__main__":
    top_freq = product_of_top_three()
    print(top_freq)
    bottom_freq = product_of_bottom_three()
    print(bottom_freq)
    top_freq = product_of_top_three_dict()
    print(top_freq)
    bottom_freq = product_of_bottom_three_dict()
    print(bottom_freq)
