class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        s=str(x)
        for i in range (len(s)):
          rev= s[::-1]
          if rev==s:
            return True
          else:
            return False