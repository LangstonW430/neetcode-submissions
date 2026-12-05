class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        middle = (left + right) // 2
        
        while True:   
            if nums[left] > nums[middle]:
                right = middle
                middle = (left + right) // 2
            elif nums[right] < nums[middle]:
                left = middle
                middle = (left + right) // 2
            else:
                return nums[left]
            if middle == left:
                return nums[right]

    
        