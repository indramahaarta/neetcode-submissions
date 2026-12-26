class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == '0' or num2 == '0': return "0"

        l1, l2 = len(num1), len(num2)
        if l1 < l2:
            l1, l2 = l2, l1
            num1, num2 = num2, num1 

        # print(num1, num2)

        num = 0
        for i in range(l2):
            carry = 0
            temp_num = 0
            for j in range(l1):
                x, y = l2-1-i, l1-1-j
                ni = ord(num2[x]) - ord('0')
                nj = ord(num1[y]) - ord('0')
                # print("--", ni, nj)
                res = ni * nj + carry
                md = res % 10
                carry = res // 10
                temp_num += (10 ** j) * md
            
            temp_num += (10 ** l1) * carry
            # print(temp_num)

            num += (10 ** i) * temp_num
        
        return str(num)





