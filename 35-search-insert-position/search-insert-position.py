class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        start = 0
        end = len(nums) - 1
        pos = -1
        while(start<=end):
            mid = start + (end - start)//2
            if target == nums[mid]:
                pos = mid
                break
            elif target < nums[mid]:
                end = mid - 1
            else:
                start = mid + 1
        
        if pos == -1:
            return end + 1
        return pos


            

