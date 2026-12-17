class Solution(object):
    def subarraysDivByK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        map={0:1}
        pre=0
        count=0
        for num in nums:
            pre+=num
            remainder=pre%k
            if(remainder<0):
                remainder+=k
            count+=map.get(remainder,0)
            map[remainder]=map.get(remainder,0)+1
        return count

        