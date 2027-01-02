# Title: Max Frequency Character Difference

# Problem Description:
# You are given a string s consisting of lowercase English letters. 
# Your task is to find the difference between the frequency of the character 
# that appears most frequently in the string and the frequency of the character 
# that appears least frequently (among characters that appear at least once).

# Example 1:
# Input: s = "banana"
# Output: 2
# Explanation: 'a' appears 3 times, 'n' appears 2 times, and 'b' appears 1 time.
# The maximum frequency is 3 and the minimum frequency is 1. 
# Difference = 3 - 1 = 2.

# Example 2:
# Input: s = "aaaaa"
# Output: 0
# Explanation: 'a' appears 5 times. Max frequency is 5, min frequency is 5.
# Difference = 5 - 5 = 0.

# Example 3:
# Input: s = "leetcode"
# Output: 1
# Explanation: 'e' appears 3 times. 'l', 't', 'c', 'o', 'd' appear 1 time each.
# Max frequency is 3, min frequency is 1. Difference = 3 - 1 = 2.
# Wait, correction: 'e' is 3, others are 1. 3 - 1 = 2.

class Solution:
    def maxFrequencyDifference(self, s: str) -> int:
        """
        Calculates the difference between the maximum and minimum character frequencies.
        """
        if not s:
            return 0
        
        # Dictionary to store the frequency of each character
        counts = {}
        for char in s:
            counts[char] = counts.get(char, 0) + 1
            
        # Extract all frequency values
        frequencies = counts.values()
        
        # Calculate the difference between the max and min frequencies
        return max(frequencies) - min(frequencies)

# Approach Explanation:
# 1. We use a hash map (dictionary in Python) to count the occurrences of each character in the string.
# 2. We iterate through the string once to populate this dictionary.
# 3. After counting, we look at the values stored in the dictionary, which represent the frequencies.
# 4. We find the maximum value and the minimum value among these frequencies.
# 5. The result is the difference between the maximum and minimum values.

# Time Complexity: O(N)
# We traverse the string of length N once to count frequencies, 
# and then we traverse the dictionary of unique characters (at most 26 for English letters).
# Thus, the time complexity is linear relative to the input size.

# Space Complexity: O(1) or O(K)
# We store counts for each unique character. Since there are at most 26 lowercase 
# English letters, the space used by the dictionary is constant O(1). 
# If the character set were larger, it would be O(K) where K is the number of unique characters.

def run_tests():
    sol = Solution()
    
    test_cases = [
        {"input": "banana", "expected": 2},
        {"input": "aaaaa", "expected": 0},
        {"input": "leetcode", "expected": 2},
        {"input": "aabbcc", "expected": 0},
        {"input": "abcde", "expected": 0},
        {"input": "racecar", "expected": 1} # r:2, a:2, c:2, e:1 -> 2-1 = 1
    ]
    
    for i, test in enumerate(test_cases):
        result = sol.maxFrequencyDifference(test["input"])
        status = "PASSED" if result == test["expected"] else "FAILED"
        print(f"Test Case {i+1}: Input='{test['input']}', Expected={test['expected']}, Result={result} - {status}")

if __name__ == "__main__":
    run_tests()
