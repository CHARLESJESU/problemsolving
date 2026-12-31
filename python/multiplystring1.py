class Solution(object):
    def multiply(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        if num1=="0" or num2=="0":
            return 0
        result=[0]*(len(num1)+len(num2))
        p1=0
        p2=0
        for i in range(len(num1)-1,-1,-1):
            for j in range(len(num2)-1,-1,-1):
                answer=((ord(num1[i])-ord('0'))*(ord(num2[j])-ord('0')))+p2
                p1=answer%10
                p2=answer//10
                result[i+j]+=p1
                print(result)
                
    
s=Solution()
print(s.multiply("123", "45")) 