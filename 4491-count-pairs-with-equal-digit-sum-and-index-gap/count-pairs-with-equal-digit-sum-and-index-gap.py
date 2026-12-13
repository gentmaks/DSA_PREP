class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def get_sum_digits(num):
            tally = 0
            while num:
                tally += num % 10
                num //= 10
            return tally

        freq = collections.defaultdict(int)
        total = 0
        for i in range(d, len(nums)):
            freq[get_sum_digits(nums[i - d])] += 1
            total += freq[get_sum_digits(nums[i])]
        return total