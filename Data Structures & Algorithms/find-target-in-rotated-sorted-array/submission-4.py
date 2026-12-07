class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            middle = (left + right) // 2
            first, second, last = nums[left], nums[middle], nums[right]

            if target == second:
                return middle


            if first <= second:
                if first <= target < second:
                    right = middle - 1
                else:
                    left = middle + 1

            else:
                if second < target <= last:
                    left = middle + 1
                else:
                    right = middle - 1

        return -1