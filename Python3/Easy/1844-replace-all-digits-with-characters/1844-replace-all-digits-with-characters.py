class Solution:
    def replaceDigits(self, s: str) -> str:
        n=len(s)
        res=s[0]
        for i in range(1,n):
            if i%2!=0:
                alp=chr(ord(s[i-1])+int(s[i]))
                res+=alp
                continue
            res+=s[i]
        return res