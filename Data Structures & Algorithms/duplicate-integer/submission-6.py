class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # # so we know set only allows keys no value
        # seen = set()
        # # loop through nums
        # for i in nums:
        #     # if i not in seen means we have not seen it before we will add it to the set
        #     if i not in seen:
        #         seen.add(i)
        #     # The else is if it is in which equals to duplicate
        #     else:
        #         return True
        # return False

        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False

        