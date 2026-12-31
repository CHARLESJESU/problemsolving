class Solution:
    def trap(self, height: list[int]) -> int:
        n=len(height)

        maxleft=[0]*n
        maxright=[0]*n
        maxleft[0]=height[0]
        for i in range(1,n):
            maxleft[i]=max(maxleft[i-1],height[i])
        maxright[n-1]=height[n-1]
        for i in range(n-2,-1,-1):
            maxright[i]=max(maxright[i+1],height[i])
        maxwater=0
        for i in range(n):
            waterlevel=min(maxright[i],maxleft[i])
            wateratindex=waterlevel-height[i]
            maxwater+=wateratindex
        return maxwater

            

a=Solution()
print(a.trap([0,1,0,2,1,0,1,3,2,1,2,1]))