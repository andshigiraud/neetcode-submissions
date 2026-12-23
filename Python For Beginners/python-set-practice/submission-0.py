from typing import List

def contains_duplicate(words: List[str]) -> bool:
    result = {}
    for char in words:
        if char not in result:
            result[char]  = 1
        else: 
            result[char] += 1
    if result[char] >=2:
        return True
    return False

# do not modify code below this line
print(contains_duplicate(["hello", "world", "hello"]))
print(contains_duplicate(["hello", "world", "i", "am", "great"]))
print(contains_duplicate(["hello", "hello", "hello"]))
print(contains_duplicate(["Hello", "hellooo", "hello"]))
