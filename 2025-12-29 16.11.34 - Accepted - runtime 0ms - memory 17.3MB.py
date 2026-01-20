class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        single_digit_sum = sum(x for x in nums if x < 10)
        double_digit_sum = sum(x for x in nums if x >= 10)
        # Alice wins if she can pick a group with strictly greater sum
        return single_digit_sum != double_digit_sum