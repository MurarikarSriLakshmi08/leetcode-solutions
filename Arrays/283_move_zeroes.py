class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        position = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[position], nums[i] = nums[i], nums[position]
                position += 1
