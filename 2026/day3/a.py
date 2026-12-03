import os
import sys

def count_squares(grid: list[list[str]]) -> int:
    h = len(grid)
    row_cols = [[j for j, val in enumerate(row) if val == "#"] for row in grid]
    count = 0
    for i, cols in enumerate(row_cols):
        for a, j in enumerate(cols):
            for k in cols[a+1:]:
                d = k - j
                if d >= h - i:
                    break
                if grid[i+d][j] == grid[i+d][k] == "#":
                    count += 1
    return count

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
