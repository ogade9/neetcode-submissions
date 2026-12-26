import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #piles[i] = number of bananas in the ith pile
        #so piles[0] number of bananas in the 1st pile
        #choose k, k is the rate of eating bananas each hour e.g 5 bananas per hour
        #each hour pick one pile and eat k bananas or entire pile 
        #return the minimum integer k bananas that you can eat all the bananas with h hours
        #find sum of bananas
        #helper function that takes in k and gives me the totalhours
        def valid_k(val):
            total_sum = 0
            for i in range(len(piles)):
                rate_of_piles = math.ceil(piles[i]/val)
                total_sum += rate_of_piles
            return total_sum <= h
        left = 1
        right = max(piles)
        while left < right:
            k = (left+right)//2
            if valid_k(k):
                right = k
            else:
                left = k + 1            
        return left

        
        