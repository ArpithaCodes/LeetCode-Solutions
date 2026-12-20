class Solution:
    def isPalindrome(self, x: int) -> bool:
        revnum=0
        duplicate=x
        revnum=0
        while x>0:
            ld=x%10
            revnum=(revnum*10)+ld
            x=x//10
        if duplicate == revnum:
            return True
        else:
            return False