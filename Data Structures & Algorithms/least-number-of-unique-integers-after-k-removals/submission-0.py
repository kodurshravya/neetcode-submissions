from collections import Counter
from typing import List

class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        counts = Counter(arr)
        sorted_counts = sorted(counts.values())
        unique_types = len(sorted_counts)
        
        for count in sorted_counts:
            if k >= count:
                k -= count
                unique_types -= 1
            else:
                break
                
        return unique_types