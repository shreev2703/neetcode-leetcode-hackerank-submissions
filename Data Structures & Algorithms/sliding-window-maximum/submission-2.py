class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()
        left = right = 0

        #deque is a double ended queue in python - which here is saving the indices in order bc index gives us what the number is by doing nums[i] and  

        while right < len(nums):
            # maintains decreasing order and kicks out weaker elements from the back and with knowing the index we can see whether if the index is still within ouru window or fell out. 

            while q and nums[q[-1]] <= nums[right]:
                q.pop()
            q.append(right)

            # checks if the left wall has left a high number champion behind, sees if its index is out of the sliding window box
            if left > q[0]:
                q.popleft()

            # once window reached size k, record max and slide left pointer forward 
            if (right+1) >= k:
                output.append(nums[q[0]])
                left += 1

            #expand to the right, most of them are detaiils and the if is for edge cases that get activated based of what.
            right += 1

        return output