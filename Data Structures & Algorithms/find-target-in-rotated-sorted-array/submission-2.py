class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            m = (left + right) // 2
            if nums[m] == target:
                return m

            if nums[m] >= nums[left]:
                # checks if target in left half 
                if nums[left] <= target < nums[m]:
                    right = m - 1
                else:
                    left = m + 1
            else:
                #checks if its in right side
                if nums[m] < target <= nums[right]:
                    left = m + 1
                else:
                    right = m - 1
                    
        return -1
