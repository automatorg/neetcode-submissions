class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        cum = set(nums)
        if len(nums) != len(cum):
            return True
        else:
            return False