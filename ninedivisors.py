class Solution:
    def countNumbers(self, n):
        import math
        import bisect
        
        limit = math.isqrt(n)
        
        if limit < 2:
            return 0
        
        # Sieve of Eratosthenes up to sqrt(n)
        sieve = [True] * (limit + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, math.isqrt(limit) + 1):
            if sieve[i]:
                for j in range(i * i, limit + 1, i):
                    sieve[j] = False
        
        primes = [i for i in range(2, limit + 1) if sieve[i]]
        
        count = 0
        
        # Case 1: p^8 <= n
        for p in primes:
            if p ** 8 <= n:
                count += 1
            else:
                break
        
        # Case 2: p^2 * q^2 <= n  =>  p * q <= sqrt(n), with p < q
        for i, p in enumerate(primes):
            if p * p > limit:  # since q > p, p*q > p*p > limit
                break
            max_q = limit // p
            # Count primes q in (p, max_q]
            idx = bisect.bisect_right(primes, max_q)
            valid = idx - (i + 1)
            if valid > 0:
                count += valid
        
        return count