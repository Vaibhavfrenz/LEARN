def containDuplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False

# Test cases
test_cases = [
    ([1, 2, 3, 1], True),           # Has duplicate: 1
    ([1, 2, 3, 4], False),         # No duplicates
    ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),  # Multiple duplicates
    ([1], False),                   # Single element
    ([], False),                    # Empty array
    ([1, 2], False),               # Two different elements
    ([5, 5], True),                # Two same elements
]

print("Testing Contains Duplicate Solution")
print("=" * 40)

for i, (nums, expected) in enumerate(test_cases, 1):
    result = containDuplicate(nums)
    status = "✅ PASS" if result == expected else "❌ FAIL"
    
    print(f"Test {i}: {status}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Got:      {result}")
    print()