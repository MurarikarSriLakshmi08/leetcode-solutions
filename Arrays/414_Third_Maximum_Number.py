class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        distinct = set(nums)
        largest = max(distinct)

        if len(distinct) < 3:
            return largest

        distinct.remove(largest)
        second = max(distinct)
        distinct.remove(second)

        return max(distinct)
