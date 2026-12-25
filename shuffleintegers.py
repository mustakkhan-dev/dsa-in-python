class Solution:
    def shuffleArray(self, arr):
        n = len(arr)
        if n <= 2:
            return
        
        # We need to permute indices 0 to n-2. Index n-1 stays at n-1.
        # The mapping for the new position of an element at index i is:
        # P(i) = (2 * i) % (n - 1)
        
        for i in range(1, n - 1):
            # Check if i is the start of a cycle (i.e., the minimum element in its cycle)
            curr = (2 * i) % (n - 1)
            is_leader = True
            while curr != i:
                if curr < i:
                    is_leader = False
                    break
                curr = (2 * curr) % (n - 1)
            
            if not is_leader:
                continue
                
            # Process the cycle starting at i
            temp = arr[i]
            curr = i
            next_idx = (2 * curr) % (n - 1)
            
            while next_idx != i:
                next_temp = arr[next_idx]
                arr[next_idx] = temp
                temp = next_temp
                curr = next_idx
                next_idx = (2 * curr) % (n - 1)
                
            arr[i] = temp