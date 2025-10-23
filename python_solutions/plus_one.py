def plusOne(digits):
    """
    LeetCode 66: Plus One
    
    You are given a large integer represented as an integer array digits, 
    where each digits[i] is the ith digit of the integer. The digits are 
    ordered from most significant to least significant in left-to-right order. 
    The large integer does not contain any leading zeros.

    Increment the large integer by one and return the resulting array of digits.
    
    Args:
        digits: List of integers representing a number
        
    Returns:
        List of integers representing the number + 1
        
    Examples:
        plusOne([1,2,3]) -> [1,2,4]
        plusOne([4,3,2,1]) -> [4,3,2,2] 
        plusOne([9]) -> [1,0]
    """
    # TODO: Write your solution here
    pass

# Test cases
if __name__ == "__main__":
    # Test case 1
    result1 = plusOne([1,2,3])
    print(f"Test 1: plusOne([1,2,3]) = {result1}")
    print(f"Expected: [1,2,4], Got: {result1}")
    print(f"✅ PASS" if result1 == [1,2,4] else "❌ FAIL")
    print()
    
    # Test case 2
    result2 = plusOne([4,3,2,1])
    print(f"Test 2: plusOne([4,3,2,1]) = {result2}")
    print(f"Expected: [4,3,2,2], Got: {result2}")
    print(f"✅ PASS" if result2 == [4,3,2,2] else "❌ FAIL")
    print()
    
    # Test case 3
    result3 = plusOne([9])
    print(f"Test 3: plusOne([9]) = {result3}")
    print(f"Expected: [1,0], Got: {result3}")
    print(f"✅ PASS" if result3 == [1,0] else "❌ FAIL")
    print()
    
    # Edge case: multiple 9s
    result4 = plusOne([9,9,9])
    print(f"Test 4: plusOne([9,9,9]) = {result4}")
    print(f"Expected: [1,0,0,0], Got: {result4}")
    print(f"✅ PASS" if result4 == [1,0,0,0] else "❌ FAIL")
    print()
    
    # Edge case: single digit
    result5 = plusOne([0])
    print(f"Test 5: plusOne([0]) = {result5}")
    print(f"Expected: [1], Got: {result5}")
    print(f"✅ PASS" if result5 == [1] else "❌ FAIL")