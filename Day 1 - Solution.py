"""The first approach that comes to my mind is to create a fixed array of size 1000 (As i noticed input range is 1 -1000) and initialize all elements to 0.
Then for each input increase the value at that index by 1. Finally we can interate through the whole array and find the top 3 values"""

# Approach Name : Frequency Array Approach
# Time Complexity : O(N) , where N is the number of input lines
# Space Complexity : O(1)


INPUT_FILE = "Day 1 - Part 1 - Input.txt"
MAX_VALUE = 1000

def build_frequency_array ( filename: str, size: int = MAX_VALUE ) -> list[int]:
    """Read numbers from file and return a frequency array (1-indexed conceptually)."""
    freq_array = [0] * size 
    with open( filename, "r" ) as f: 
        for line in f: 
            number  = int(line.strip()) 
            freq_array[ number - 1] += 1 
    return freq_array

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

def product_of_top_three(filename: str = INPUT_FILE) -> int:
    """Main orchestration: build frequencies → find top 3 → return product."""
    freq = build_frequency_array(filename)
    first, second, third = find_top_three_indices(freq)

    # Convert back to 1-based numbers
    return (first + 1) * (second + 1) * (third + 1)

def product_of_bottom_three(filename: str = INPUT_FILE) -> int:
    """Main orchestration: build frequencies → find bottom 3 → return product."""
    freq = build_frequency_array(filename)
    first, second, third = find_bottom_three_indices(freq)

    # Convert back to 1-based numbers
    return (first + 1) * (second + 1) * (third + 1)


""""""

if __name__ == "__main__":
    top_freq = product_of_top_three()
    print(top_freq)
    bottom_freq = product_of_bottom_three()
    print(bottom_freq)
