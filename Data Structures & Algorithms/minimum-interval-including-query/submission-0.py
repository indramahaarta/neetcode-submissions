class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda x: (x[0], x[1]))
        minHeap = []
        hashMap = {}
        for i in range(len(queries)):
            q = queries[i]
            if q not in hashMap: hashMap[q] = []
            hashMap[q].append(i)
        
        i = 0
        res = [-1]*len(queries)
        for k in sorted(hashMap.keys()):
            while i < len(intervals) and intervals[i][0] <= k:
                heapq.heappush(minHeap, (intervals[i][1] - intervals[i][0] + 1, intervals[i][1]))
                i += 1
            
            while minHeap and minHeap[0][1] < k:
                heapq.heappop(minHeap)

            for idx in hashMap[k]: # i is index of queries
                res[idx] = minHeap[0][0] if minHeap else -1
        
        return res
                
            

            



        