class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i = 0
        n = len(s)
        for word in words:
            for ch in word:
                if i < n and ch == s[i]:
                    i += 1
                else:
                    # s ended early or the current character does not match
                    return False
            if i == n:
                # The prefix condition is satisfied
                return True
        # s still has characters left after all words have been traversed
        return False