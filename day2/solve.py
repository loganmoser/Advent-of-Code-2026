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

    print(distance)


if __name__ == "__main__":
    main()
