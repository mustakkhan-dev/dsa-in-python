class Solution:
    def primeFac(self, n):
        result = []
        
        if n <= 1:
            return result
        
        # Check for factor 2 separately so we can skip even numbers later
        if n % 2 == 0:
            result.append(2)
            while n % 2 == 0:
                n //= 2
        
        # Check odd factors from 3 upwards
        p = 3
        while p * p <= n:
            if n % p == 0:
                result.append(p)
                while n % p == 0:
                    n //= p
            p += 2
        
        # If remaining n is greater than 1, it is a prime factor
        if n > 1:
            result.append(n)
        
        return result