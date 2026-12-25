class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)
        isnega=False
        if x<0:
            x*=-1
            isnega=True
        limit = 8 if isnega else 7
        temp=0
        while x>0:
            num=x%10
            x//=10
            if temp > INT_MAX // 10:
                return 0

            if temp == INT_MAX // 10 and num > limit:
                return 0
            temp*=10
            temp+=num
        if isnega:
            temp*=-1
        

        
        return temp

        