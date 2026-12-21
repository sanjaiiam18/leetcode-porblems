class Solution(object):
    def merge_sort(self,nums):
        if len(nums) <= 1:
            return nums
        mid=len(nums)//2
        left=self.merge_sort(nums[:mid])
        right=self.merge_sort(nums[mid:])
        result=[]
        while left and right:
            if left[0]<=right[0]:
                result.append(left.pop(0))
            else:
                result.append(right.pop(0))
        result.extend(left)
        result.extend(right)
        return result

    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        sort_arr=self.merge_sort(nums)
        return sort_arr[len(nums)//2]