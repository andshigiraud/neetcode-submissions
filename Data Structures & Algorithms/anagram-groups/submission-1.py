class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # two string are anagrams of each other if we take them and sort them ang get the same result
        
        # so first I create an hashmap with a default of a list
        result = defaultdict(list)
        for word in strs:
            count = [0] * 26 # this is basically having rows of 26 0's for the alphabet characters
            for char in word:
                count[ord(char) - ord("a")] +=1
            result[tuple(count)].append(word)

            # we are returning a list of all 
        return list(result.values())

        
    

        