class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        l=[]
        for i in matrix:
            l.append(sum(i))
        return l


# another
class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        res=[]
        for i in matrix:
            c=0
            for j in i:
                if j==1:
                    c+=1
            res.append(c)
        return res
      
