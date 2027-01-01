class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merged = []
        i = j = 0
        n, m = len(word1), len(word2)

        while i < n and j < m:
            merged.append(word1[i])
            merged.append(word2[j])
            i += 1
            j += 1

        if i < n:
            merged.append(word1[i:])
        if j < m:
            merged.append(word2[j:])

        return "".join(merged)        