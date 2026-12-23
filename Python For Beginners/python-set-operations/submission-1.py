from typing import List

def count_unique_words(words: List[str]) -> int:
    word = set(words)
    # count = 0
    # for w in word:
    #     count+=1
    # return count

    return len(word)

    

# do not modify code below this line
print(count_unique_words(["hello", "world", "hello", "goodbye"]))
print(count_unique_words(["hello", "world", "i", "am", "world"]))
print(count_unique_words(["hello", "hello", "hello"]))
print(count_unique_words([]))
