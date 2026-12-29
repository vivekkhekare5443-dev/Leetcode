class Solution(object):
    def isPalindrome(self, s):
        s = s.lower()

        clean = ""

        for ch in s:
            if ch.isdigit():
                clean += ch
            elif ch.isalpha():
                clean+=ch
        rev = clean[::-1]

        if rev == clean:
            return True
        else:
            return False