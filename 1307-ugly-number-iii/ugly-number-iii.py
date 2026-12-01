from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Helper function to calculate Least Common Multiple
        def lcm(x: int, y: int) -> int:
            return x * y // gcd(x, y)

        # Calculate LCMs for pairs and triplet
        lcm_ab = lcm(a, b)
        lcm_bc = lcm(b, c)
        lcm_ac = lcm(a, c)
        lcm_abc = lcm(lcm_ab, c)

        def feasible(x: int) -> bool:
            """Check if there are at least n ugly numbers <= x."""
            count = (x // a + x // b + x // c
                    - x // lcm_ab - x // lcm_bc - x // lcm_ac
                    + x // lcm_abc)
            return count >= n

        # Binary search range: minimum is 1, maximum is 2 * 10^9
        left, right = 1, 2 * 10**9
        first_true_index = -1

        # Binary search to find the smallest x where count >= n
        while left <= right:
            mid = (left + right) // 2

            if feasible(mid):
                first_true_index = mid
                right = mid - 1
            else:
                left = mid + 1

        return first_true_index

