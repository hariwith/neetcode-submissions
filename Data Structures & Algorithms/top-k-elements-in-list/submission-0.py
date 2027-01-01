from operator import itemgetter
from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for i in nums:
            if i not in d:
                d[i] = 1
            else:
                d[i]+=1
        d = dict(sorted(d.items(), key=itemgetter(1), reverse=True))
        ans = list(d.keys())
        return ans[:k]
        