class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        ret = ""
        for i in range(len(strs[0])):
            print(ret)
            for s in strs:
                if i == len(s) or s[i] != strs[0][i]:
                    return ret
            ret += strs[0][i]
        return ret