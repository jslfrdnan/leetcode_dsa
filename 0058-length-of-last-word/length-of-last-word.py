class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        i = len(s) - 1
        lenght = 0 
        while s[i] == " ":
            i -= 1
        while s[i] != " " and i >= 0:
            lenght += 1
            i -= 1
        return lenght