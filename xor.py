class Solution:
    def findXOR(self, l: int, r: int) -> int:
        def xorUpTo(n):
            rem = n % 4
            if rem == 0:
                return n
            if rem == 1:
                return 1
            if rem == 2:
                return n + 1
            return 0
        
        return xorUpTo(r) ^ xorUpTo(l - 1)