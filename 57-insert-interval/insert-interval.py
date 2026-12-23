class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        #pre-merged, merged, post merged
        newStart, newEnd = newInterval
        ans = []
        inserted = False
        for interval in intervals:
            start, end = interval
            #doesnt overlap
            if end < newStart:
                ans.append(interval)
            elif start > newEnd:
                if not inserted:
                    ans.append([newStart, newEnd])
                    inserted = True  
                ans.append(interval)
            else:
                newStart = min(start, newStart)
                newEnd = max(end, newEnd)
        #check if inserted
        if not inserted:
            ans.append([newStart, newEnd])
        return ans
        
        

        