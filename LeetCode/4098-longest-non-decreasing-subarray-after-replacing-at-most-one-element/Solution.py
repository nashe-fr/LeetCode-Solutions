class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        # pref[i]: length of longest non-decreasing subarray ending at i
        pref = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1
                
        # suff[i]: length of longest non-decreasing subarray starting at i
        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1
                
        # base case
        ans = max(pref)
        
        for i in range(n):
            left = pref[i - 1] if i > 0 else 0
            right = suff[i + 1] if i < n - 1 else 0
            
            # case 1 n 2: extend left subarray or right subarray by 1
            ans = max(ans, left + 1, right + 1)
            
            # case 3: bridge left and right subarrays through index i
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left + 1 + right)
                
        return ans       