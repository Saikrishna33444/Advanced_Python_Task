#Kids With the Greatest Number of Candies
class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        max_candy = max(candies)
        return [i + extraCandies >= max_candy for i in candies]

