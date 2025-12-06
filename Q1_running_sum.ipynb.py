#Running Sum of 1D Array
class Solution(object):
    def runningSum(self, nums):
        nu = []
        total = 0
        for i in nums:
            total += i
            nu.append(total)
        return nu
