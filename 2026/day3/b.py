import os
import sys

def count_squares(grid: list[list[str]]) -> int:
    h = len(grid)
    vals = [(i, j) for i, row in enumerate(grid) for j, val in enumerate(row) if val == "#"]
    candidates = set()
    for i, val1 in enumerate(vals):
        for j, val2 in enumerate(vals[i+1:]):
            dr = val2[0] - val1[0]
            dc = val2[1] - val1[1]
            if dr > 0 and dc > 0:
                continue
            if (val2[0] + dc, val2[1] - dr) in vals and (val1[0] + dc, val1[1] - dr) in vals:
                # print(val1, val2, (val2[0] + dc, val2[1] - dr), (val1[0] + dc, val1[1] - dr))
                candidates.add(tuple(sorted((val1, val2, (val2[0] + dc, val2[1] - dr), (val1[0] + dc, val1[1] - dr)))))
    return len(candidates)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python a.py <input_file>")
        sys.exit(1)
    file_name = sys.argv[1]
    if not os.path.exists(file_name):
        print(f"File {file_name} does not exist")
        sys.exit(1)
    with open(file_name, "r", encoding="utf-8") as file:
        data = file.read().strip()
        grid = data.split("\n")
        grid = [list(row) for row in grid]
        print(count_squares(grid))
