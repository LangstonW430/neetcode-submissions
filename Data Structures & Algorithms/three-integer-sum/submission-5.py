class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums)
        soln = set()

        for i, num in enumerate(nums_sorted):
            j = i + 1
            k = len(nums) - 1

            while j < k:
                left = nums_sorted[j]
                right = nums_sorted[k]
                total = left + right

                if total == -num:
                    soln.add((left, num, right))
                    k -= 1
                    j += 1
                elif total > -num:
                    k -= 1
                else:
                    j += 1
        
        return [list(x) for x in soln]

        