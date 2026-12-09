class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      if len(s)!=len(t):
        return False
      dT={}
      dS={}
      for x in t:
          dT[x]= dT.get(x,0)+1
      for x in s:
          dS[x]=dS.get(x,0)+1
      return dS==dT