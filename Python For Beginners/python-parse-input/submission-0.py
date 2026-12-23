from typing import List

def read_integers() -> List[int]:
    value = input()
    return [int(i) for i in value.split(",")]

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
