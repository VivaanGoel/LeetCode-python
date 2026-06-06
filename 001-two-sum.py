class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = target
        l = len(nums)
        for i in range(l):
            d = n - nums[i]
            try:
                j = nums.index(d)
            except ValueError:
                continue
            if j == i:
                continue
            return [i, j]
