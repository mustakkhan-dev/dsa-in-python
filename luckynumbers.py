class Solution:
    def isLucky(self, n):
        pos = n
        k = 2
        while pos >= k:
            if pos % k == 0:
                return False
            pos -= pos // k
            k += 1
        return True