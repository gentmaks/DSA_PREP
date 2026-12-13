class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        limit = max(nums) - min(nums)
        is_prime = bytearray([1]) * (limit + 1)
        is_prime[0] = 0
        if limit >= 1:
            is_prime[1] = 0
        for p in range(2, isqrt(limit) + 1):
            if is_prime[p]:
                is_prime[p*p::p] = bytearray(len(range(p*p, limit + 1, p)))
                
        memo = {}
        def dp(i):
            if i == len(nums):
                return 0
            if i in memo:
                return memo[i]
            res = 1
            for k in range(i + 1, len(nums)):
                if is_prime[abs(nums[k] - nums[i])]:
                    res = max(res, 1 + dp(k))
            memo[i] = res
            return res
        return max([dp(i) for i in range(len(nums))])