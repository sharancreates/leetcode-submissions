class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)

        left_sum = 0
        min_diff = float('inf')
        ans = 0

        for i in range(n):
            left_sum += nums[i]

            i1 = i + 1
            last = n - i - 1

            avg1 = left_sum // i1

            if last == 0:
                avg2 = 0
            else:
                avg2 = (total - left_sum) // last

            difference = abs(avg1 - avg2)

            if difference < min_diff:
                min_diff = difference
                ans = i

        return ans