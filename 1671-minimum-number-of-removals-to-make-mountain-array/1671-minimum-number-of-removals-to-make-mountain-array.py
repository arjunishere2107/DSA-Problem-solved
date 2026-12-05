class Solution:

    def minimumMountainRemovals(self, nums):

        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Step 1: Find LIS ending at each index
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    left[i] = max(left[i], left[j] + 1)

        # Step 2: Find decreasing subsequence starting at each index
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                if nums[j] < nums[i]:
                    right[i] = max(right[i], right[j] + 1)

        # Step 3: Find the longest mountain
        longest_mountain = 0

        for i in range(n):
            if left[i] > 1 and right[i] > 1:
                mountain_length = left[i] + right[i] - 1
                longest_mountain = max(
                    longest_mountain,
                    mountain_length
                )

        # Step 4: Minimum removals
        return n - longest_mountain