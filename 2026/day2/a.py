import os
import sys

REPEATING_COLORS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def get_steps(program: str) -> int:
    curr = "r"
    steps = 0
    for item in program:
        if REPEATING_COLORS[item] > REPEATING_COLORS[curr]:
            steps_taken = REPEATING_COLORS[item] - REPEATING_COLORS[curr]
            curr = item
        else:
            steps_taken = 6 + REPEATING_COLORS[item] - REPEATING_COLORS[curr]
            curr = item
        steps += steps_taken
    return steps

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python a.py <input_file>")
        sys.exit(1)
    file_name = sys.argv[1]
    if not os.path.exists(file_name):
        print(f"File {file_name} does not exist")
        sys.exit(1)
    with open(file_name, "r", encoding="utf-8") as file:
        data = file.read()
        print(get_steps(data.strip()))
