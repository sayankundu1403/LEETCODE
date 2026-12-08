class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        min_diff = float("inf")
        prefix = 0
        suffix = sum(nums)

        for i, num in enumerate(nums):
            prefix += num
            suffix -= num

            left_avg = prefix // (i + 1)
            right_avg = 0 if i == n - 1 else suffix // (n - 1 - i)
            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                ans = i

        return ans
