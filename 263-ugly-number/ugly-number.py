class Solution:
    def isUgly(self, n: int) -> bool:
        if n == 0:
            return False
        while n != 1:
            hasDivided = False
            for i in [2, 3, 5]:
                if n % i == 0:
                    n = n / i
                    hasDivided = True
            if not hasDivided:
                return False
        return True
                
        