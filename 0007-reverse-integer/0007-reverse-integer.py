class Solution:
    def reverse(self, x: int) -> int:
        reverse = 0
        sign = -1 if x < 0 else 1
        x = abs(x)

        while x > 0:
            ld = x % 10
            x = x // 10

            if reverse > (2**31 - 1) // 10:
                return 0

            if reverse == (2**31 - 1) // 10 and ld > 7:
                return 0

            reverse = (reverse * 10) + ld

        return reverse * sign