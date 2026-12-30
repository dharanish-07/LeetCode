class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        l={}
        for s in arr:
            l[s]= l.get(s,0)+1
        for s in arr:
            if l[s]==1:
                k-=1
                if k==0:
                    return s
        return ""
