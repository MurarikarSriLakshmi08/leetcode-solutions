class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        prefix_sum = 0
        count = 0
        prefix_counts = {0: 1}

        for num in nums:
            prefix_sum += num
            count += prefix_counts.get(prefix_sum - goal, 0)
            prefix_counts[prefix_sum] = prefix_counts.get(prefix_sum, 0) + 1

        return count
