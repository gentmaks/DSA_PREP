class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 10 ** 9 + 7
        """
        Combinatorics problem:
        0 -> 26
        0 + k -> 25  
        """ 
        return (26 ** k * 25 ** (n - k)) % MOD