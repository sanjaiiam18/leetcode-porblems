class Solution(object):

    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        a=nums1
        b=nums2
        if len(a)>len(b):
            a,b=b,a
        total=len(a)+len(b)
        half=(total+1)//2
        left=0
        right=len(a)
        while left<=right:

            i=(left+right)//2
            j=half-i
            aleft=float('-inf') if i==0 else a[i-1]
            aright=float('inf') if i==len(a) else a[i]
            bleft=float('-inf') if j==0 else b[j-1]
            bright=float('inf') if j==len(b) else b[j]
            if aleft<=bright and bleft<=aright:
                if total%2:
                    return max(aleft,bleft)
                return (max(aleft,bleft)+min(aright,bright))/2.0
            elif aleft>bright:
                right=i-1
            else:
                left=i+1
            

        