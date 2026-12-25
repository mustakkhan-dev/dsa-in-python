class Solution:
    def towerOfHanoi(self, n: int, fromm: int, to: int, aux: int) -> int:
        # The minimum number of moves to transfer n disks is 2^n - 1.
        # Using bitwise shift for O(1) time complexity.
        return (1 << n) - 1