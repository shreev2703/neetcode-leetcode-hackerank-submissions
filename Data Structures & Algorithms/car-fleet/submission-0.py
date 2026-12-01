class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #sorts pair and combines into one tuple the speed and position of each paired together and puts them in descending order.
        pair = sorted(zip(position, speed), reverse=True)
        
        stack = []
        for position, speed in pair:
            #calculate the time
            time = ((target-position)/speed)
            
            #forms a new stack if first push or time of the car is slower than time which makes it a new fleet
            if not stack or time > stack[-1]:
                stack.append(time)
            
        return len(stack)