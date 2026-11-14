class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        res = float('inf')
        for length in range(l, r+1):
            for i in range(len(nums) - length + 1):
                s = sum(nums[i:i + length])
                if s > 0:
                    res = min(res, s)
        return res if res != float('inf') else -1