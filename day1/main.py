import os
from collections import Counter


def main():
    base_path = os.path.join(os.getcwd(), "day1")
    file_path = os.path.join(base_path, "input.txt")
    with open(file_path, 'r') as f:
        counts = Counter(f.readlines())
    top_3 = counts.most_common(3)

    result = int(str.strip(top_3[0][0]))

    for i in range(1, 3):
        result *= int(str.strip(top_3[i][0]))

    print(result)

    # Get the lowest 3 item counts
    lowest_3 = sorted(counts.items(), key = lambda x: x[1])[:3] # sort on the second value of the tuple
    print(lowest_3)
    lowest_3 = [int(str.strip(x[0])) for x in lowest_3]
    low_result = lowest_3[0]
    for i in range(1,3):
        low_result *= lowest_3[i]
    print(low_result)
if __name__ == "__main__":
    main()
