class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        #binary search on the shorter array, think its the best option
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        low, high = 0, m

        while low <= high:
            part1 = (low + high) // 2
            part2 = (m + n + 1) // 2 - part1

            #handle edge cases where a partition is completely empty
            max_left1 = float('-inf') if part1 == 0 else nums1[part1 - 1]
            min_right1 = float('inf') if part1 == m else nums1[part1]

            max_left2 = float('-inf') if part2 == 0 else nums2[part2 - 1]
            min_right2 = float('inf') if part2 == n else nums2[part2]

            #found correct partition
            if max_left1 <= min_right2 and max_left2 <= min_right1:
                if (m + n) % 2 == 1:
                    return float(max(max_left1, max_left2))
                return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2.0
            #to far right in nums1, move left
            elif max_left1 > min_right2:
                high = part1 - 1
            #too far left in nums1, move right
            else:
                low = part1 + 1        