def plusOne(digits):
    # Work backwards through the original array
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    
    # If we get here, all digits were 9
    return [1] + digits

# Test cases
test_cases = [
    ([1, 2, 3], [1, 2, 4]),
    ([9], [1, 0]),
    ([9, 9, 9], [1, 0, 0, 0]),
    ([4, 3, 2, 1], [4, 3, 2, 2]),
    ([1, 9], [2, 0]),
    ([9, 8, 9], [9, 9, 0])
]

print("Testing Plus One - Cleaner Approach")
print("=" * 40)

for i, (input_digits, expected) in enumerate(test_cases, 1):
    # Make a copy since the function modifies the input
    input_copy = input_digits.copy()
    result = plusOne(input_copy)
    
    status = "✅ PASS" if result == expected else "❌ FAIL"
    
    print(f"Test {i}: {status}")
    print(f"  Input:    {input_digits}")
    print(f"  Expected: {expected}")
    print(f"  Got:      {result}")
    print()