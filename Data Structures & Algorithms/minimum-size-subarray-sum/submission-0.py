class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        n = len(nums)

        low , high = 0 , 0

        res = float('inf')

        window_sum = 0

        while(high < n):

            window_sum += nums[high]

            while(window_sum >= target):

                window_len = (high - low) + 1

                res = min(res,window_len)

                window_sum -= nums[low]

                low += 1

            high += 1

        return 0 if res == float('inf') else res
        