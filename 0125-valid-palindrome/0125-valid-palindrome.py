class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(ch.lower() for ch in s if ch.isalnum())
        def palindrome(left, right):

            if left >= right:
                return True

            if s[left] != s[right]:
                return False

            return palindrome(left + 1, right - 1)

        return palindrome(0, len(s) - 1)


