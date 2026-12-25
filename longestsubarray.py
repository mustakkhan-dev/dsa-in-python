class Solution:
    def maxEvenOdd(self, arr):
        max_len = 1
        curr_len = 1
        
        for i in range(1, len(arr)):
            # Check if the current element and the previous element have different parities
            if (arr[i] & 1) != (arr[i-1] & 1):
                curr_len += 1
                if curr_len > max_len:
                    max_len = curr_len
            else:
                # Reset the current length if parities are the same
                curr_len = 1
                
        return max_len