class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hashmap = {}
        for i in range(len(s)):
            ch = s[i]
            if ch not in hashmap: hashmap[ch] = [i, i]
            else: hashmap[ch][1] = i
        
        sorted_values = sorted(list(hashmap.values()), key=lambda x: [x[0], x[1]])
        out = []
        print(sorted_values)
        prev = sorted_values[0][0]
        last = sorted_values[0][1]
        for i in range(1, len(sorted_values) + 1):
            if i == len(sorted_values):
                out.append(max(last, sorted_values[i-1][1]) - prev + 1)
                continue

            _, b = sorted_values[i-1]
            x, _ = sorted_values[i]
            last = max(b, last) 

            if last < x:
                out.append(last - prev + 1)
                prev = x
        
        return out



        

        


                



        