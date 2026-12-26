class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulb_status = [0] * 101
        for bulb in bulbs:
            bulb_status[bulb] ^= 1
        return [i for i in range(1, 101) if bulb_status[i] == 1]
