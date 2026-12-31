"""
Problem Title: New Year's Eve Countdown

Problem Description:
On New Year's Eve, December 31, 2026, you are given a list of integers 'clocks' where each element 
represents the number of seconds remaining until midnight on a specific clock. 
You are also given an integer 'threshold'. 

Your task is to count and return the number of clocks that have 'threshold' or fewer seconds 
remaining until they strike midnight.

Input:
- clocks: A list of integers (0 <= clocks[i] <= 10^5)
- threshold: An integer (0 <= threshold <= 10^5)

Output:
- An integer representing the count of clocks meeting the criteria.

Example 1:
Input: clocks = [10, 60, 5, 120], threshold = 10
Output: 2
Explanation: The clocks with 10 and 5 seconds remaining are within the threshold of 10.

Example 2:
Input: clocks = [100, 200, 300], threshold = 50
Output: 0
Explanation: No clocks have 50 or fewer seconds remaining.

Example 3:
Input: clocks = [0, 1, 2], threshold = 2
Output: 3
Explanation: All clocks are within the threshold of 2.
"""

def count_midnight_clocks(clocks: list[int], threshold: int) -> int:
    """
    Counts the number of clocks with seconds remaining less than or equal to the threshold.
    """
    # Initialize a counter to keep track of clocks within the threshold
    count = 0
    
    # Iterate through each clock's remaining time in the list
    for time_remaining in clocks:
        # Check if the current clock's time is less than or equal to the threshold
        if time_remaining <= threshold:
            count += 1
            
    return count

"""
Approach:
The problem asks us to filter a list based on a condition (value <= threshold) and count 
how many elements satisfy it. We use a simple linear scan (iteration) through the list 
and increment a counter whenever the condition is met.

Time Complexity: O(n)
We iterate through the list 'clocks' exactly once, where n is the number of elements in the list.

Space Complexity: O(1)
We only use a single integer variable 'count' to store the result, regardless of the input size.
"""

# --- Executable Test Code ---

def run_tests():
    test_cases = [
        {
            "clocks": [10, 60, 5, 120],
            "threshold": 10,
            "expected": 2
        },
        {
            "clocks": [100, 200, 300],
            "threshold": 50,
            "expected": 0
        },
        {
            "clocks": [0, 1, 2],
            "threshold": 2,
            "expected": 3
        },
        {
            "clocks": [5, 5, 5, 5],
            "threshold": 5,
            "expected": 4
        },
        {
            "clocks": [],
            "threshold": 10,
            "expected": 0
        }
    ]

    print("Running New Year's Eve Countdown Tests...")
    for i, test in enumerate(test_cases):
        result = count_midnight_clocks(test["clocks"], test["threshold"])
        status = "PASSED" if result == test["expected"] else "FAILED"
        print(f"Test Case {i + 1}: {status} (Expected {test['expected']}, Got {result})")

if __name__ == "__main__":
    run_tests()
