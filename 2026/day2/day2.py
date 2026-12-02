from pathlib import Path


def read_file(filename: Path) -> str:
    with open(filename, 'r') as f:
        return f.readline()


def get_count(path: dict[str, int], instructions: str):
    total = 0
    prev_char = "r"
    for character in instructions:
        distance = path[character] - path[prev_char]
        if distance <= 0:
            total += 6
        total += distance
        prev_char = character

    return total

def rearrange_distance(path: dict[str, int], instructions: str) -> int:
    rout = {"r": 7, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
    rainbow_program = "".join(sorted(instructions, key=rout.get, reverse=True))
    return get_count(path, rainbow_program)

if __name__ == "__main__":
    route = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

    print(get_count(route, read_file(Path("example.txt"))))
    print(rearrange_distance(route, read_file(Path("example.txt"))))
    print(get_count(route, read_file(Path("data.txt"))))
    print(rearrange_distance(route, read_file(Path("data.txt"))))