import sys
from pathlib import Path

def count_lines(path):
    return sum(1 for _ in Path(path).open())

if __name__ == '__main__':
    print(count_lines(sys.argv[1]))
