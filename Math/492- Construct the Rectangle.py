class Solution:
    def constructRectangle(self, area: int) -> list[int]:
        w = math.isqrt(area) // isqrt = integer Square root

        while area % w != 0:
            w -= 1
        return [area//w,w]
