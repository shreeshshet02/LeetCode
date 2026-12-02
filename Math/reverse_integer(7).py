# class Solution:
#     def reverse(self, x: int) -> int:
#         rev = 0
#         if x < 0:
#             sign = -1
#         else:
#             sign = 1
#         while x != 0:
#             rem = x % 10
#             x = x // 10
#             rev = rev * 10 + rem
#         return rev * sign

# got to know that in python division for negative numbers works like this
# -123 % 10   ->  7
# -123 // 10  -> -13

#3rd trial
class Solution:
    def reverse(self, x: int) -> int:
        rev = 0
        if x < 0:
            sign = -1
            x = -x
            limit = 2**31
        else:
            sign = 1
            limit = 2**31 - 1

        while x != 0:
            rem = x % 10
            x = x // 10
            if rev > limit // 10 or (rev == limit // 10 and rem > limit % 10):
                return 0
                
            rev = rev * 10 + rem

        return rev * sign