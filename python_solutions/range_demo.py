def demonstrate_range():
    digits = [1, 2, 3]
    print(f"digits = {digits}")
    print(f"len(digits) = {len(digits)}")
    print(f"len(digits) - 1 = {len(digits) - 1}")
    print()
    
    print("range(len(digits) - 1, -1, -1) breakdown:")
    print(f"range({len(digits) - 1}, -1, -1)")
    print(f"range(2, -1, -1)")
    print()
    
    print("This generates indices:")
    indices = list(range(len(digits) - 1, -1, -1))
    print(f"Indices: {indices}")
    print()
    
    print("Accessing elements in reverse order:")
    for i in range(len(digits) - 1, -1, -1):
        print(f"  i = {i}, digits[{i}] = {digits[i]}")
    print()
    
    # Compare with other ways to iterate backwards
    print("Other ways to iterate backwards:")
    
    print("\n1. Using reversed() with enumerate:")
    for i, val in enumerate(reversed(digits)):
        actual_index = len(digits) - 1 - i
        print(f"  i = {actual_index}, digits[{actual_index}] = {val}")
    
    print("\n2. Using negative indexing:")
    for i in range(len(digits)):
        index = -(i + 1)
        print(f"  digits[{index}] = {digits[index]}")
    
    print("\n3. Manual calculation:")
    for i in range(len(digits)):
        index = len(digits) - 1 - i
        print(f"  i = {index}, digits[{index}] = {digits[index]}")

# Test with different array sizes
def test_different_sizes():
    test_arrays = [
        [5],           # Single element
        [1, 2],        # Two elements  
        [1, 2, 3, 4],  # Four elements
        []             # Empty array
    ]
    
    for arr in test_arrays:
        print(f"\nArray: {arr}")
        if arr:  # Only if not empty
            indices = list(range(len(arr) - 1, -1, -1))
            print(f"Reverse indices: {indices}")
            print("Iteration:")
            for i in range(len(arr) - 1, -1, -1):
                print(f"  i = {i}, arr[{i}] = {arr[i]}")
        else:
            print("Empty array - no iteration")

if __name__ == "__main__":
    demonstrate_range()
    print("\n" + "="*50)
    test_different_sizes()