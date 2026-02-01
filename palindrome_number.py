class Solution:
    def isPalindrome(self, x: int) -> bool:
        rev = 0
        if x < 0:
            return False
        elif x == 0:
            return True
        elif x>rev:
            remainder = x % 10
            print(remainder)
            if remainder == 0:
                return False
        while x>rev:
            remainder = x % 10
            rev = rev * 10 + remainder
            x //= 10
        if x == rev:
            return True
        elif x == rev//10:
            return True
        return False
