class Solution(object):
    def merge_sort(self,nums):
        if len(nums)<=1:
            return nums
        mid=len(nums)/2
        left=self.merge_sort(nums[:mid])
        right=self.merge_sort(nums[mid:])
        i,j=0,0
        result=[]
        while i<len(left) and j<len(right):
            if left[i]<=right[j]:
                result.append(left[i])
                i+=1
            else:
                result.append(right[j])
                j+=1
        result.extend(left[i:])
        result.extend(right[j:])
        return result


        
    def heightChecker(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        count=0
        required=self.merge_sort(heights)
        for i in range(len(heights)):
            if heights[i]!=required[i]:
                count+=1
        return count