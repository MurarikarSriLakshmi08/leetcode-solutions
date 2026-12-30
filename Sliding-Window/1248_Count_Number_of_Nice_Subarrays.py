class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        odd_count = 0
        result = 0
        prefix_counts = {0: 1}

        for num in nums:
            if num % 2 == 1:
                odd_count += 1

            result += prefix_counts.get(odd_count - k, 0)

            prefix_counts[odd_count] = prefix_counts.get(odd_count, 0) + 1

        return result
