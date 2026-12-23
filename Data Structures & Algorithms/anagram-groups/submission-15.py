class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=defaultdict(list)
        for n in strs:
            sortS=''.join(sorted(n))
            res[sortS].append(n)
        return list(res.values())