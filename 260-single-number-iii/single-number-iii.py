class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:

        result = 0

        for num in nums:
            result ^= num

        rightmost = result & -result

        a = 0
        b = 0

        for num in nums:
            if num & rightmost:
                a ^= num
            else:
                b ^= num

        return [a, b]




