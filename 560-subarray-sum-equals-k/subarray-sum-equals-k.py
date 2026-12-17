class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        map={}
        pre=0
        count=0
        map[0]=1
        for num in nums:
            pre=pre+num
            req=pre-k
            count+=map.get(req,0)
            map[pre]=map.get(pre,0)+1
        return count