class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        idea:
        count the number of car fleets that will arrive at destination and car fleets basically form when a car behind another car catches up to it at any arbitrary position even at mile target 

        constraints: 
        len(position) == len(sped) every car needs a position and speed 
        can speed[i] be <= 0 - NO
        can position[i] be < 0 - NO
        can target be <= 0 - NO
        position[i] is unique so we can't have car fleets at the very start 

        x               
                        x
                            x 
                  x
              x
        0 1 2 3 4 5 6 7 8 9 10 11 12
        
        cars in front become a bottleneck for the cars behind them 
        car at 10 will reach target in 1 step
        car at 8 will reach target in 1 step 

        since 8 catches up with 10 they become a fleet and this fleet has a speed which is the min of the fleet aka 2

        since we are merging cars -> fleet use a stack since it takes bigger parties of cars and merges it accurate into one smaller fleet 

        stack = [[10, 2], ]

        car at 5 reaches target in about 5 steps

        stack = [[10, 2], [5,1], [0, 1]]
        '''

        cars = []
        n = len(speed)

        for i in range(n):
            cars.append([position[i], speed[i]])

        #sort cars by descending position and analyze by inspecting cars in front first as they are bottlenecks
        cars.sort(key=lambda x: x[0], reverse=True)
        
        stack = []
        '''
            cars = [[6,3], [8,2]], target = 10

            stack = [[8,2]]
            
            stack = [[8,2]]
            inc. [6,3]

            curr = 10 - 6 / 3 = 2 
            prev = 10 - 8 / 2 = 1
        '''
        for car in cars: 
            #will the car behind catch up to the car already on the stack aka the car in front 
            if stack:
                curr_time = (target - car[0]) / (car[1])
                prev_time = (target - stack[-1][0]) / (stack[-1][1])
            
                if curr_time <= prev_time:
                    prev = stack.pop()
                    stack.append([prev[0], min(prev[1], car[1])])
                else:
                    stack.append(car)
            else:
                stack.append(car)
        return len(stack)