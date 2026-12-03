class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        count = {}

        # Step 1: Count elements in nums1
        for num in nums1:
            count[num] = count.get(num, 0) + 1

        result = []

        # Step 2: Check elements from nums2
        for num in nums2:
            if count.get(num, 0) > 0:
                result.append(num)
                count[num] -= 1

        return result
        