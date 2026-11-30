class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # 2 2 2 1 1
        # 3 3 3 2 2 1 1
        # 4 4 4 3 3 2 2 1 1
        # 5 5 5 4 4 3 3 2 2 1 1

        t, r, l, b = 0, len(matrix[0])-1, 0, len(matrix)-1
        i, j = 0, 0
        d = 'r'
        ans = []
        while len(ans) < len(matrix[0]) * len(matrix):
            ans.append(matrix[i][j])

            if len(ans) >= len(matrix[0]) * len(matrix): break

            match d:
                case 'r':
                    if j + 1 > r:
                        d = 'b'
                        t += 1
                        i += 1
                    else:
                        j += 1
                case 'b':
                    if i + 1 > b:
                        d = 'l'
                        r -= 1
                        j -= 1
                    else:
                        i += 1
                case 'l':
                    if j - 1 < l:
                        d = 't'
                        b -= 1
                        i -= 1
                    else:
                        j -= 1
                case 't':
                    if i - 1 < t:
                        d = 'r'
                        l += 1
                        j += 1
                    else:
                        i -= 1
                case _:
                    continue
        
        return ans


            

        


"""

"""