class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        reversed_half = 0
        if x < 0:
            return False
        if x % 10 == 0 and x != 0:
            return False
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x = x // 10
            print(reversed_half, x)
        return x == reversed_half or x == reversed_half // 10
        