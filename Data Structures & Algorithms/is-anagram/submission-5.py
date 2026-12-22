class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_S = {}
        count_T = {}
        for char in s:
            if char not in count_S:
                count_S[char] = 1
            else:
                count_S[char] +=1
            
        
        for char in t:
            if char not in count_T:
                count_T[char] =1
            else:
                count_T[char] +=1
            

        if count_S == count_T:
            return True
        return False
       
       
        
            