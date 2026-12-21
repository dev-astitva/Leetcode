class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        s_len=len(s)
        temp=""
        curr_len=0
        for word in words:
            if curr_len>=s_len:
                return False
            temp+=word
            curr_len+=len(word)
            if temp==s:
                return True
        return False