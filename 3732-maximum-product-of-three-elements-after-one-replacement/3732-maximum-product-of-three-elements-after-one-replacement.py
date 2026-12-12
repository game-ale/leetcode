class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx = 0
        mx2 = 0
        for x in nums:
            x = abs(x)
            if x > mx:
                mx2 = mx
                mx = x
            elif x > mx2:
                mx2 = x
        return mx * mx2 * 100000