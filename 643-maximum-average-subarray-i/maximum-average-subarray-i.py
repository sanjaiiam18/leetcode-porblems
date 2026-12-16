class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        left=0
        sum=0
        for i in range(0,k):
            sum+=nums[i]
        
        maxsum=sum
        for right in range(k,len(nums)):
            sum-=nums[right-k]
            sum+=nums[right]
            maxsum=max(maxsum,sum)    
        avg = float(maxsum) / k
  
        return avg

