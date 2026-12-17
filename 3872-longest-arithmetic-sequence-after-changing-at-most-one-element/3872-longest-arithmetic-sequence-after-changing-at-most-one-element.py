class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        # pre[i]: the longest arithmetic subarray ending at nums[i]
        # Store the length and common difference, respectively
        pre = [[1, 0] for _ in range(n)]

        ans = 1

        for i in range(1, n):
            d = nums[i] - nums[i - 1]

            if pre[i - 1][1] == d:
                pre[i] = [pre[i - 1][0] + 1, d]
            else:
                pre[i] = [2, d]

            ans = max(ans, pre[i][0])

        # The entire array is already an arithmetic subarray
        if ans == n:
            return n

        # Modify an element adjacent to the longest arithmetic subarray;
        # this always increases its length by 1
        ans += 1

        # suf[i]: the longest arithmetic subarray starting at nums[i]
        suf = [[1, 0] for _ in range(n)]

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]

            if suf[i + 1][1] == d:
                suf[i] = [suf[i + 1][0] + 1, d]
            else:
                suf[i] = [2, d]

        # Enumerate the element to modify
        for i in range(1, n - 1):
            d = nums[i + 1] - nums[i - 1]

            # The modified element must be an integer
            if d % 2 != 0:
                continue

            diff = d // 2

            # Case 1: Append two elements to the left arithmetic subarray
            if pre[i - 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + 2)

            # Case 2: Prepend two elements to the right arithmetic subarray
            if suf[i + 1][1] == diff:
                ans = max(ans, suf[i + 1][0] + 2)

            # Case 3: Connect the arithmetic subarrays on both sides
            if pre[i - 1][1] == diff and suf[i + 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + suf[i + 1][0] + 1)

        return ans