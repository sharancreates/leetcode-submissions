class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_pos = [-1] * 26
        total_appeal = 0
        
        for i, char in enumerate(s):
            idx = ord(char) - ord('a')
            total_appeal += (i - last_pos[idx]) * (n - i)
            last_pos[idx] = i
            
        return total_appeal
