class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        pre=0
        maxlen=0
        map={0:-1}
        for i,num in enumerate(nums):
            if num==0:
                pre-=1
            else:
                pre+=1
            if pre in map:
                leng=i-map[pre]
                maxlen=max(maxlen,leng)
            else:
                map[pre]=i
        return maxlen