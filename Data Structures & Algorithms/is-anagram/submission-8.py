class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictS={}
        dictT={}
        if len(s)!= len(t):
            return False
        for i,x in enumerate(s):
            dictS[x] = dictS.get(x,0)+1
        for i,x in enumerate(t):
            dictT[x] = dictT.get(x,0)+1
        return dictS == dictT

        
    
    
        

            
        
        