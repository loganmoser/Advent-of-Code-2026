from collections import Counter
import os


def main():
    if "day2" not in os.getcwd():
        base_dir = os.path.join(os.getcwd(), "day2")
    else:
        base_dir = os.getcwd()

    input_path = os.path.join(base_dir, "input.txt")

    # read program instructions to loop through
    with open(input_path, 'r') as f:
        program = str.strip(f.read())

    # generate steps for program long enough to loop through
    path = "roygbv" * 1000

    distance = 0 # track the total distance traveled
    for instruction in program:
        i = 1 # track index we're currently at this will also increment the distance, start at the next letter
        while path[i] != instruction: # if the current letter doesn't match where we are in the path
            i += 1
        distance += i
        path = path[i:] # start at the next node in the path

    print(f"Total distance: {distance}")

    # Part 2 - make the longest possible path
    # making a counter of what letters are available and a distances dict to see how far away
    # and a disatnaces dictionary shows how far away a node is from every other kind of node
    program_counts = Counter(program)
    distances = { "r": { "r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
                  "o": { "r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
                  "y": { "r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
                  "g": { "r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
                  "b": { "r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
                  "v": { "r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
                 }
    # We start at a red node
    current_node = "r"
    length = 0

    for _ in range(len(program)):
        # Get the next node based on max distance from current node
        # then make sure we have that node still available in our counts
        current_distances = distances.get(current_node)
        new_node, max_distance = max(current_distances.items(), key=lambda x: x[1])
        # Find a way to go to the next biggest distance if we've used all of the max nodes
        # This check will make sure the count i 0 or the max node exists in the counter
        while program_counts.get(new_node) == 0 or program_counts.get(new_node) is None:
            for node in distances:
                distances.get(node).pop(new_node)
            print(current_distances)
            new_node, max_distance = max(current_distances.items(), key=lambda x: x[1])
        
        program_counts[new_node] -= 1
        length += max_distance
        current_node = new_node

    print(f"Max distance: {length}")
    print(program_counts)


if __name__ == "__main__":
    main()
