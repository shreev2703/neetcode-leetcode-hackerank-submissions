class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        #the array is a linked list essentialy u start at node 0 (index 0) and that references something for example [1] and that the next index you look at and the loop goes on. U then continue the slow and fast pointers until they collide which means they find a point in the infinite loop where they collide. This means that we can leave the slow pointer whre it is at that collision spot and that make a new poinnter all the way from the bottom. Then kepe increasing both those slow pointers and the first slow will keep on going in the infinite loop and where they collide first the slow first and slow second is the actual entrance of the infinite while loop and that the duplicate number. while true creates a intentional while loop.
        slow = 0
        fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        slow2 = 0

        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow