class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False

        pref = [n] * m
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j < n:
                pref[i] = j
                j += 1
            else:
                break

        if pref[m - 1] < n:
            return True

        suff = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        for i in range(m):
            left_bound = -1 if i == 0 else pref[i - 1]
            right_bound = n if i == m - 1 else suff[i + 1]
            if left_bound + 1 < right_bound:
                return True

        return False
