class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        max_count=0
        count=0
        for i in range(0,k):
            if(s[i] in ['a','e','i','o','u']):
                count+=1
        max_count=count
        for i in range(k,len(s)):
            if(s[i-k]in ['a','e','i','o','u']):
                count-=1
            
            if(s[i] in ['a','e','i','o','u']):
                count+=1
            max_count=max(max_count,count)
        return max_count

        