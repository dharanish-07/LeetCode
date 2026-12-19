//
class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        num1 = nums[::-1]
        return (nums + num1)
      
