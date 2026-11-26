class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        wtask = set(nums)
        if len(wtask) != len(nums):
            return True
        else:
            return False