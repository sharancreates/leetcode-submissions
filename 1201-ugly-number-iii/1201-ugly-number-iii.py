import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(a, b, c)

        left, right = 1, 2 * (10**9)
        
        while left < right:
            i = (left + right) // 2
            
            x = (i // a) + (i // b) + (i // c) - (i // ab) - (i // bc) - (i // ac) + (i // abc)
            
            if x < n:
                left = i + 1
            else:
                right = i
                
        return left
