import os
from collections import Counter


def main():
    base_path = os.path.join(os.getcwd(), "day1")
    file_path = os.path.join(base_path, "input.txt")
    with open(file_path, 'r') as f:
        counts = Counter(f.readlines())
    top_3 = counts.most_common(5)

    result = int(str.strip(top_3[0][0]))
    for i in range(1, 3):
        result *= int(str.strip(top_3[i][0]))

    print(result)


if __name__ == "__main__":
    main()
