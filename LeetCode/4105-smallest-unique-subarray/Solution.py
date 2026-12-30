class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1

        base1, mod1 = 1315423911, (1 << 61) - 1
        base2, mod2 = 1000003, 1000000009

        #powers
        pow1 = [1] * (n + 1)
        pow2 = [1] * (n + 1)
        for i in range(n):
            pow1[i + 1] = (pow1[i] * base1) % mod1
            pow2[i + 1] = (pow2[i] * base2) % mod2

        #prefix hashes,, "1-indexed values to avoid 0-aliasing"
        pref1 = [0] * (n + 1)
        pref2 = [0] * (n + 1)
        for i, x in enumerate(nums):
            v = x + 1
            pref1[i + 1] = (pref1[i] * base1 + v) % mod1
            pref2[i + 1] = (pref2[i] * base2 + v) % mod2

        def has_unique_len(length: int) -> bool:
            seen = set()
            duplicates = set()
            p1, p2 = pow1[length], pow2[length]
            for i in range(n - length + 1):
                j = i + length
                h1 = (pref1[j] - pref1[i] * p1) % mod1
                h2 = (pref2[j] - pref2[i] * p2) % mod2
                key = (h1 << 32) ^ h2
                if key in duplicates:
                    continue
                if key in seen:
                    seen.remove(key)
                    duplicates.add(key)
                else:
                    seen.add(key)
            return len(seen) > 0

        lo, hi = 1, n
        ans = n
        while lo <= hi:
            mid = (lo + hi) // 2
            if has_unique_len(mid):
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1
        return ans        