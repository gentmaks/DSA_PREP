class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        banned = set(deadends)
        if "0000" in banned:
            return -1
        q = collections.deque([("0000", 0)])
        seen = set(["0000"])
        delta = (1, -1)
        while q:
            curr, moves = q.popleft()
            if curr == target:
                return moves
            for i in range(4):
                for dt in delta:
                    digit = int(curr[i])
                    digit = (digit + dt) % 10
                    new_lock = curr[:i] + str(digit) + curr[i + 1:]
                    if new_lock in seen or new_lock in banned:
                        continue
                    seen.add(new_lock)
                    q.append((new_lock, moves + 1))
        return -1