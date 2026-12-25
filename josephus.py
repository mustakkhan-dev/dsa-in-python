class Solution:
    def josephus(self, n, k):
        # pos represents the 0-based index of the survivor
        pos = 0
        for i in range(2, n + 1):
            pos = (pos + k) % i
        # Convert to 1-based index
        return pos + 1