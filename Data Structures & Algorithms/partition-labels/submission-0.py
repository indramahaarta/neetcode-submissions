class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hashmap = {} # [min_idx, max_idx]
        for i in range(len(s)):
            ch = s[i]
            if ch not in hashmap: hashmap[ch] = [i, i]
            else: hashmap[ch][1] = i
        
        out = []
        def helper(start, cur_index, st):
            nonlocal out
            if cur_index == len(s):
                if start != cur_index:
                    out.append(cur_index - start)
                return
            
            added = False
            if s[cur_index] not in st:
                added = True

            if added: st.add(s[cur_index]) 
            
            clear = True
            for ch in st:
                if hashmap[ch][1] > cur_index:
                    clear = False
            
            if not clear:
                helper(start, cur_index + 1, st)
            else:
                out.append(cur_index+1-start)
                helper(cur_index + 1, cur_index + 1, st)
            
            if added: st.remove(s[cur_index])
        
        helper(0, 0, set())
        return out


        

        


                



        