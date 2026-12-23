'''this is the brute force approach where we use two nested loops and traverse through the array to find the indices of the numbers that can return the target number.
the time complexity is O(n^2)
the space complexity is O(1)'''

# class Solution:
#     def twoSum(self, numbers: List[int], target: int) -> List[int]:
#         for i in range(len(numbers)):
#             for j in range(i + 1, len(numbers)):
#                 if numbers[i] + numbers[j] == target:
#                     return [i + 1, j + 1]
#         return []


'''the optimal solution for this problem would be to utilize the two pointers approach. since the array is sorted, we can approach this problem by finding the sum of the values at the pointers l and r. if the sum is too big for the target, we move the r inwards, and if the sum is too small, we move the l inwards. this helps us to quickly close in on the solution without extra space utilization.
the time complexity is O(n)
the space complexity is O(1) '''

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l,r = 0, len(numbers) - 1

        while l < r:
            curSum = numbers[l] + numbers[r]

            if curSum > target:
                r -= 1
            elif curSum < target:
                l += 1
            else:
                return [l+1, r+1]
        return []

