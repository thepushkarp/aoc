import os
import sys

def get_top_three_most_freq(text: str) -> list[int]:
    freq = dict[int, int]()
    for line in text.splitlines():
        freq[int(line)] = freq.get(int(line), 0) + 1
    return sorted(freq.items(), key=lambda x: x[1], reverse=True)[:3]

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
        most_freq = get_top_three_most_freq(data)
        print(most_freq)
        print(most_freq[0][0] * most_freq[1][0] * most_freq[2][0])
