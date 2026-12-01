class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = [[]]
        for num in nums:
            for i in range(len(result)):
                result.append(result[i] + [num])
        return result
        
        