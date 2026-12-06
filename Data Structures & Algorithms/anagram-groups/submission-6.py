class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        array = defaultdict(list)

        
        for i in strs:
            count  = [0] * 26
            for c in i:
                count[ord(c) - ord('a')] += 1

            array[tuple(count)].append(i)

        
        
        l = []
        for v in array.values():
            l.append(v)

        return l