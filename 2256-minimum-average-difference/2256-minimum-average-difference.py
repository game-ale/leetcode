class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        
        min_diff = float('inf')
        ans_index = 0
        
        for i in range(n):
            left_sum += nums[i]
            right_sum = total_sum - left_sum
            
            left_avg = left_sum // (i + 1)
            # Handle the i == n - 1 edge case to avoid ZeroDivisionError
            right_avg = 0 if i == n - 1 else right_sum // (n - i - 1)
            
            diff = abs(left_avg - right_avg)
            
            if diff < min_diff:
                min_diff = diff
                ans_index = i
                
        return ans_index