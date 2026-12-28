class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        prev2,prev1 = cost[0], cost[1]
        for i in range(2,len(cost)):
            temp=prev1
            prev1 =cost[i]+min(prev1,prev2)
            prev2=temp
        return min(prev1,prev2)