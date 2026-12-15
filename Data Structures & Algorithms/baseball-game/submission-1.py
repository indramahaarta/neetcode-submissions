class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for o in operations:
            match o:
                case "+":
                    m = max(0, len(stack)-2)
                    stack.append(sum(stack[m:]))
                case "D":
                    p = stack[-1]
                    stack.append(p*2)
                case "C":
                    stack.pop()
                case _:
                    stack.append(int(o))
        print(stack)

        return sum(stack) 
        