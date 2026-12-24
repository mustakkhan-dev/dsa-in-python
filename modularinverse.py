class Solution:    
    def modInverse(self,n,m):
        # code here
        for x in range(1, m):
            if(n * x) % m == 1:
                return x
        return -1