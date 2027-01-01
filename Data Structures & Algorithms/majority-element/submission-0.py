class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        c = 0
        cand = None
        for num in nums:
            if c == 0:
                cand = num
            c+=(1 if num == cand else -1)
        return cand 

        