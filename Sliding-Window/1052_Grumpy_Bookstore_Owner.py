
class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        satisfied = 0
        extra = 0

        for i in range(len(customers)):
            if grumpy[i] == 0:
                satisfied += customers[i]

        window = 0
        max_extra = 0

        for i in range(len(customers)):
            if grumpy[i] == 1:
                window += customers[i]

            if i >= minutes and grumpy[i - minutes] == 1:
                window -= customers[i - minutes]

            max_extra = max(max_extra, window)

        return satisfied + max_extra
      
