class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        lookup = set(nums)
        for num in nums:
            if int(str(num % 101)[::-1]) not in lookup:
                return num
        return -1