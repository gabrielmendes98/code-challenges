class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        start = 0
        end = len(numbers) - 1

        while start < end:
            finalSum = numbers[start] + numbers[end]
            if finalSum == target:
                return [start + 1, end + 1]
            elif finalSum > target:
                end -= 1
            else:
                start += 1