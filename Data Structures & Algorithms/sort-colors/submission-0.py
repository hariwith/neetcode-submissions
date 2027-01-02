class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        d = {}
        for i in nums:
            if i not in d:
                d[i] =1
            else:
                d[i]+=1
        c = 0
        for i in range(3):
            for j in range(d.get(i,0)):
                nums[c] = i
                c+=1
        