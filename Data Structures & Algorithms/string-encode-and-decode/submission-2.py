class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            s+=str(len(i))+"#"+i
        return s


    def decode(self, s: str) -> List[str]:
        res,j=[],0
        while j < len(s):
            k=j
            while s[k]!="#":
                k+=1
            length = int(s[j:k])
            res.append(s[k+1:k+1+length])
            j=k+1+length
        return res
