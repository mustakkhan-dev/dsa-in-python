class Solution:
    def totalDigits(self,n):
        # code here 
        ans, length = 0, 1
        while length <= n:
            ans = ans + n - length + 1
            length = length * 10
        return ans