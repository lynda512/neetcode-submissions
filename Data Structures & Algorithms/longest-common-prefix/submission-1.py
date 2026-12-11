class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        commonPre=strs[0]
        for i in range(1,len(strs)):
            k = 0
            while k < len(commonPre) and k < len(strs[i]) and commonPre[k] == strs[i][k]:
                k += 1
                
            commonPre=commonPre[:k]
            if not commonPre: return ""
        return commonPre
        