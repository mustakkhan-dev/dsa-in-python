class Solution:
    def visibleBuildings(self, arr):
        count = 0
        max_height = -1
        
        # Sunlight comes from the left, so a building receives sunlight
        # if its height is greater than or equal to the maximum height
        # encountered so far (equal heights do not block each other).
        for height in arr:
            if height >= max_height:
                count += 1
                max_height = height
                
        return count