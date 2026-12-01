from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        bc = lcm(b, c)
        ca = lcm(c, a)
        abc = lcm(a, b, c)

        def count_ugly(x: int):
            return (
                ((x // a) + (x // b) + (x // c))
                - ((x // ab) + (x // bc) + (x // ca))
                + x // abc
            )

        low = 1
        high = 2 * (10**9)

        while low < high:
            mid = low + (high - low) // 2
            ugly = count_ugly(mid)
            if ugly < n:
                low = mid + 1
            else:
                high = mid

        return low
