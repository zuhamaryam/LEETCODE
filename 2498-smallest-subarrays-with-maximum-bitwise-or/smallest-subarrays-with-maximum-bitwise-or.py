class Solution:
    def smallestSubarrays(self, nums: list[int]) -> list[int]:

        n = len(nums)
        answer = [0] * n

        last = [-1] * 30

        for i in range(n - 1, -1, -1):

            for bit in range(30):

                if nums[i] & (1 << bit):
                    last[bit] = i

            farthest = i

            for bit in range(30):
                if last[bit] != -1:
                    farthest = max(farthest, last[bit])

            answer[i] = farthest - i + 1

        return answer
        