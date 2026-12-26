class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        onn = []
        for d in bulbs:
            if d not in onn:
                onn.append(d)
            elif d in onn:
                onn.pop(onn.index(d))
        onn.sort()
        return onn