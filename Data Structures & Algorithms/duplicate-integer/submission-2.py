class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_set = set(nums)
        length_set = len(nums_set)
        if length_set != len(nums):
            return True
        return False
        '''
        for i in range(len(nums)):
            initial_value = nums[i]
            for j in range(i+1,len(nums)):
                if initial_value == nums[j]:
                    return True
        return False
        '''