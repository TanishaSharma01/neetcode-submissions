class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create empty dictionary
        nums_dict = {}

        # loop through the array
        for i, num in enumerate(nums):
            # look for difference in the dict
            diff = target - num
            # if already there return its index with current index
            if diff in nums_dict:
                return [nums_dict[diff], i]
            # else add in map 
            nums_dict[num] = i
