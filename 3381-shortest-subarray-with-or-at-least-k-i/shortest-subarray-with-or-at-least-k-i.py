
class Solution:
    def minimumSubarrayLength(self, nums: list[int], k: int) -> int:

        n = len(nums)
        count = [0] * 6

        left = 0
        minimum = float('inf')
        current_or = 0

        for right in range(n):

            num = nums[right]

            for bit in range(6):
                if num & (1 << bit):
                    count[bit] += 1
                    current_or |= (1 << bit)

            while left <= right and current_or >= k:

                minimum = min(minimum, right - left + 1)

                num = nums[left]

                for bit in range(6):
                    if num & (1 << bit):
                        count[bit] -= 1

                        if count[bit] == 0:
                            current_or &= ~(1 << bit)

                left += 1

        return -1 if minimum == float('inf') else minimum
