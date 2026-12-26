import math
class Solution:
    def findMin(self, nums: List[int]) -> int:
        def findLargest(n):
            size = len(n)
            left = 0
            right = size-1
            while left < right:
                middle = left+math.ceil(((right-left)/2))
                #if n[middle] == n[left]:
                #  return middle
                if n[left] < n[middle]:
                    left = middle
                else:
                    right = middle-1
            return left
        size = len(nums)
        index_smallest = findLargest(nums) + 1
        smallest = 0
        if(index_smallest == (size)):
            smallest = nums[0]
        else:
            smallest = nums[index_smallest]
        
        return smallest



