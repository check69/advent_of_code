import heapq
import math
from collections import defaultdict
from pathlib import Path


def read_file(filename: Path) -> list[int]:
    with open(filename, 'r') as f:
        return [int(line.strip()) for line in f]


def most_common_value(data: list[int]) -> int:
    counts = defaultdict(int)
    for d in data:
        counts[d] += 1

    print(counts)

    return heapq.nlargest(3, counts, key=counts.get)

def least_common_value(data: list[int]) -> int:
    counts = defaultdict(int)
    for d in data:
        counts[d] += 1

    return heapq.nsmallest(3, counts, key=counts.get)

if __name__ == "__main__":
    print(math.prod(most_common_value(read_file(Path("example1.txt")))))
    print(math.prod(least_common_value(read_file(Path("example1.txt")))))
    print(math.prod(most_common_value(read_file(Path("data1.txt")))))
    print(math.prod(least_common_value(read_file(Path("data1.txt")))))