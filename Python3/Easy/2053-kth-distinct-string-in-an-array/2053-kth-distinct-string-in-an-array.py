class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        n=len(arr)
        data={}
        for i in range(n):
            t=arr[i]
            if t in data:
                data[t]+=1
            else:
                data[t]=1
        lst=[]
        for x,y in data.items():
            if y==1:
                lst.append(x)
        if len(lst)<k:
            return ""
        return lst[k-1]