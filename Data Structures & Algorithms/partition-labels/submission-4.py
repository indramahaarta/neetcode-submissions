class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hashmap = {}
        for i in range(len(s)):
            ch = s[i]
            hashmap[ch] = i
        
        size, start, end, out = 0, 0, 0, []
        for ch in s:
            size += 1
            end = max(end, hashmap[ch])
            print(size, end, out)

            if size == end - start + 1:
                out.append(size)
                size = 0
                start = end + 1
        
        return out



        

        


                



        