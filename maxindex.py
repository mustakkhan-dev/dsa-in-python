class Solution:
    def maxIndexDiff(self, arr):
        n = len(arr)
        if n == 0:
            return 0
            
        # leftMin[i] will store the minimum value in arr[0...i]
        leftMin = [0] * n
        leftMin[0] = arr[0]
        for i in range(1, n):
            if leftMin[i-1] < arr[i]:
                leftMin[i] = leftMin[i-1]
            else:
                leftMin[i] = arr[i]
            
        # rightMax[j] will store the maximum value in arr[j...n-1]
        rightMax = [0] * n
        rightMax[n-1] = arr[n-1]
        for j in range(n-2, -1, -1):
            if rightMax[j+1] > arr[j]:
                rightMax[j] = rightMax[j+1]
            else:
                rightMax[j] = arr[j]
            
        # Two pointers to find the maximum j - i
        i = 0
        j = 0
        maxDiff = -1
        
        while i < n and j < n:
            # If the condition is satisfied, we try to maximize j - i by moving j forward
            if leftMin[i] <= rightMax[j]:
                diff = j - i
                if diff > maxDiff:
                    maxDiff = diff
                j += 1
            # If the condition is not satisfied, it means no element to the right of j 
            # can be >= leftMin[i]. So we must move i forward.
            else:
                i += 1
                
        return maxDiff