class Solution:
    def rotateArr(self, arr, d):
        n = len(arr)
        d = d % n
        
        if d == 0:
            return
            
        # Helper function to reverse a portion of the array in place
        def reverse(start, end):
            while start < end:
                arr[start], arr[end] = arr[end], arr[start]
                start += 1
                end -= 1
                
        # Reversal algorithm for array rotation:
        # 1. Reverse the first 'd' elements
        reverse(0, d - 1)
        # 2. Reverse the remaining 'n - d' elements
        reverse(d, n - 1)
        # 3. Reverse the entire array
        reverse(0, n - 1)