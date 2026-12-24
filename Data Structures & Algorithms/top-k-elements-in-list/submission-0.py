class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}
        for num in nums:
            if num not in result:
                result[num] = 1
            else:
                result[num] += 1
        # sorting the result in descending order
        sort_descending = sorted(result,key=lambda numbers: result[numbers], reverse=True) 
        return sort_descending[:k]

        