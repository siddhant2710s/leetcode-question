class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        sort = sorted(nums)
        maximum=0
        left=0
        right=len(nums)-1
        while (left<right):
            maximum=max(sort[left]+ sort[right], maximum)
            left+=1
            right-=1
        return maximum        