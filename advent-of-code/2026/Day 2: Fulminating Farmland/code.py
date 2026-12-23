#https://adventofcode.com/2026/day/2
from pathlib import Path
#roygbvroygbv

input_path: str
with open(Path(__file__).parent / "input") as input_file:
    input_path = input_file.read()

#print(input_path)

roygbv = "roygbv"

# init start to r for beginning of string before iteration

def pathLoop(node_path):
    start = "r"

    current_node = start
    total_distance = 0

    for next_node in node_path:
        if next_node == "\n":
            break
        dist = findDistance(current_node, next_node)
        total_distance += dist

        print(f"finding path for {current_node} -> {next_node}. new distance: {dist} total: {total_distance}")
        current_node = next_node

    print(f"Final Distance: {total_distance}")


    
# main function to find distance between two values
def findDistance(start: str, end: str) -> int:
    steps = __stepThroughPath(start, end)
    return steps

# simple stepthrough count of distance
def __stepThroughPath(start: str, end: str) -> int:
    start_index = roygbv.index(start)
    end_index = roygbv.index(end)

    if (end_index > start_index):
        return end_index - start_index
    elif (end_index == start_index):
        return 6
    elif end_index < start_index:
        rem_length = len(roygbv) - (start_index +1)
        return rem_length + (end_index + 1)
    else:
        print("unexpected case, returning 0")
        return 0

#test1 = __stepThroughPath("v", "b")
#test2 = __stepThroughPath("g", "o")

#pathLoop("vvvvvv")
pathLoop(input_path)