class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        dictT={}
        dictS={}
        for i,x in enumerate(s):
            dictS[x] = dictS.get(x,0)+1
        for i,x in enumerate(t):
            dictT[x] = dictT.get(x,0)+1
        return dictT == dictS