class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        n = len(nums)

        slow , fast = 0 , 1
        k = 1

        while(fast < n):

            if nums[fast] != nums[fast - 1]:

                nums[slow + 1] = nums[fast]

                slow += 1
                fast += 1
                k += 1

            else:

                fast += 1

        return k


        