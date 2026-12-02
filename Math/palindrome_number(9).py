# class Solution:
#     def isPalindrome(self, x: int) -> bool:
#         if x < 0:
#             return False
#         rev = 0
#         z = x
#         while x != 0:
#             rem = x % 10
#             x //= 10
#             rev = rev * 10 + rem
#         if z == rev:
#             return True
#         return False

#not that good

# class Solution:
#     def isPalindrome(self, x: int) -> bool:
#         if x < 0:
#             return False
#         rev = 0
#         z = x
#         while x != 0:
#             rem = x % 10
#             x //= 10
#             rev = rev * 10 + rem
#         return z == rev

#still not good

#converting into string helps a lot

class Solution:
    def isPalindrome(self, x: int) -> bool:
        x = str(x)
        return x == x[::-1]