class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        ans = [0] * n

        for first, last, seats in bookings:
            # Update every single flight in the inclusive range [first, last]
            for flight_idx in range(first - 1, last):
                ans[flight_idx] += seats

        return ans
