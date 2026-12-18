class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for asteroid in asteroids:
            if not stack:
                stack.append(asteroid)
                continue
            
            add = True
            while stack and stack[-1] > 0 and asteroid < 0:
                tail = stack[-1]
                if abs(tail) < abs(asteroid):
                    stack.pop()
                    add = True
                elif abs(tail) > abs(asteroid):
                    add = False
                    break
                else:
                    stack.pop()
                    add = False
                    break

            if add:
                stack.append(asteroid)
            
        return stack
        