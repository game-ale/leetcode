class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = sorted(Counter(s).values(), reverse=True)
        return len(s) - sum(cnt[:k])