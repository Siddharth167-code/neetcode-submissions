class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        n = len(nums)
        
        hmap = {}

        for i in range(n):

            if nums[i] in hmap:

                hmap[nums[i]] += 1

            else:

                hmap[nums[i]] = 1

        for ele , freq in hmap.items():

            if freq > n // 2:

                return ele
            