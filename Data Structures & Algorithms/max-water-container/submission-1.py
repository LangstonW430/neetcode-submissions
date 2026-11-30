class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        vol = 0

        while (i < j):
            left = heights[i]
            right = heights[j]
            newVol = min(left, right) * (j - i)
            vol = max(vol, newVol)

            if left < right:
                i += 1
            else:
                j -= 1
        
        return vol