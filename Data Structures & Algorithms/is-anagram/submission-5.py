class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        DictS={}
        DictT={}
        for x in s:
            DictS[x]= DictS.get(x,0)+1 
        for x in t:
            DictT[x]= DictT.get(x,0)+1
        return DictS==DictT

        