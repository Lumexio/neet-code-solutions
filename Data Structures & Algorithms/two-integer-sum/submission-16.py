class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hdata=dict()
        for i,n in enumerate(nums):
            com=target-n
            if com in hdata: return [hdata[com],i]
            hdata[n]=i
        return []