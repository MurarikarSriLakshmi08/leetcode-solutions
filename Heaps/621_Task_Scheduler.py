
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = [0] * 26

        for task in tasks:
            counts[ord(task) - ord('A')] += 1

        max_freq = max(counts)
        max_count = counts.count(max_freq)

        intervals = (max_freq - 1) * (n + 1) + max_count

        return max(len(tasks), intervals)
