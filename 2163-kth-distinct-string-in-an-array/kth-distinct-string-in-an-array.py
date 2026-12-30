class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        vis={}
        for ele in arr:
            if ele in vis:
                vis[ele]+=1
            else:
                vis[ele]=1
        li=[]
        for ele in arr:
            if vis[ele]==1:
                li.append(ele)
        if len(li)>=k:
            return li[k-1]
        else:
            return ""

        