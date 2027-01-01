# Problem Title: Smallest Number with Maximum Digit Sum

# Problem Description:
# Given an array of non-negative integers `nums`, find the integer that has the 
# highest sum of its digits. If there are multiple integers that share the 
# same maximum digit sum, return the smallest integer among them.
#
# A digit sum is the sum of all individual digits in a number. 
# For example, the digit sum of 123 is 1 + 2 + 3 = 6.

# Examples:
# Example 1:
# Input: nums = [18, 9, 27, 45]
# Output: 9
# Explanation: 
# - Digit sum of 18: 1+8 = 9
# - Digit sum of 9: 9
# - Digit sum of 27: 2+7 = 9
# - Digit sum of 45: 4+5 = 9
# All numbers have a digit sum of 9. The smallest number among them is 9.

# Example 2:
# Input: nums = [55, 23, 82, 11]
# Output: 55
# Explanation: 
# - Digit sum of 55: 10
# - Digit sum of 23: 5
# - Digit sum of 82: 10
# - Digit sum of 11: 2
# The maximum digit sum is 10. The numbers with this sum are 55 and 82. 
# The smaller one is 55.

# Example 3:
# Input: nums = [0, 10, 100]
# Output: 1
# Explanation: (Wait, let's use [0, 10, 5])
# Input: nums = [0, 10, 5]
# Output: 5
# Explanation: Sums are 0, 1, 5. Max sum is 5, number is 5.

import math

class Solution:
    def smallestWithMaxDigitSum(self, nums: list[int]) -> int:
        """
        Finds the smallest number in the list that has the maximum digit sum.
        """
        def get_digit_sum(n: int) -> int:
            """Helper function to calculate the sum of digits of a number."""
            s = 0
            while n > 0:
                s += n % 10
                n //= 10
            return s

        max_sum = -1
        result = float('inf')

        for num in nums:
            # Calculate digit sum for current number
            # Note: handle 0 explicitly if needed, though loop works for 0
            current_sum = get_digit_sum(num) if num > 0 else 0
            
            # If we find a higher digit sum, update both max_sum and result
            if current_sum > max_sum:
                max_sum = current_sum
                result = num
            # If we find a tie in digit sum, keep the smaller number
            elif current_sum == max_sum:
                if num < result:
                    result = num
                    
        return int(result)

# Approach Explanation:
# 1. We define a helper function `get_digit_sum` that uses the modulo (%) 
#    and floor division (//) operators to extract and sum digits of a number.
# 2. We initialize `max_sum` to -1 and `result` to infinity to track our findings.
# 3. We iterate through each number in the input list exactly once.
# 4. For each number, we compare its digit sum to the `max_sum` found so far.
# 5. If the current sum is strictly greater, we update our records.
# 6. If the current sum is equal to `max_sum`, we update our result only if 
#     the current number is smaller than our previous candidate.
# 7. This ensures we find the maximum digit sum while prioritizing the 
#    smaller value in case of ties.

# Time Complexity: O(N * D)
# Where N is the number of elements in the input list and D is the average 
# number of digits in the integers (log10 of the value). 
# Since D is small (max 10 for a 32-bit int), this is effectively O(N).

# Space Complexity: O(1)
# We only use a few variables to store the current max sum and the result, 
# regardless of the input size.

# Test Execution Code:
if __name__ == "__main__":
    sol = Solution()
    
    # Test Case 1: Tie in sums, different values
    test1 = [18, 9, 27, 45]
    result1 = sol.smallestWithMaxDigitSum(test1)
    print(f"Test Case 1: Input {test1}, Expected 9, Got {result1}")
    assert result1 == 9

    # Test Case 2: Different sums
    test2 = [55, 23, 82, 11]
    result2 = sol.smallestWithMaxDigitSum(test2)
    print(f"Test Case 2: Input {test2}, Expected 55, Got {result2}")
    assert result2 == 55

    # Test Case 3: Single element and zeros
    test3 = [0, 10, 5, 100]
    result3 = sol.smallestWithMaxDigitSum(test3)
    print(f"Test Case 3: Input {test3}, Expected 5, Got {result3}")
    assert result3 == 5

    # Test Case 4: Larger numbers
    test4 = [999, 1000, 10000, 27]
    result4 = sol.smallestWithMaxDigitSum(test4)
    print(f"Test Case 4: Input {test4}, Expected 999, Got {result4}")
    assert result4 == 999

    print("\nAll test cases passed successfully!")
