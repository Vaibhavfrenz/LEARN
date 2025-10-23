import time

def demonstrate_big_o():
    print("Big O Notation Demonstration")
    print("=" * 40)
    
    # Different input sizes
    sizes = [10, 100, 1000]
    
    for n in sizes:
        arr = list(range(n))
        print(f"\nInput size: {n}")
        
        # O(1) - Constant time
        start = time.time()
        first = arr[0] if arr else None  # Always same time
        end = time.time()
        print(f"O(1) operation: {(end - start) * 1000:.4f}ms")
        
        # O(n) - Linear time  
        start = time.time()
        total = sum(arr)  # Goes through each element once
        end = time.time()
        print(f"O(n) operation: {(end - start) * 1000:.4f}ms")
        
        # O(n²) - Quadratic time (only for smaller inputs)
        if n <= 100:  # Skip for large n - would take too long!
            start = time.time()
            pairs = 0
            for i in arr:
                for j in arr:
                    pairs += 1  # n × n operations
            end = time.time()
            print(f"O(n²) operation: {(end - start) * 1000:.4f}ms")

def complexity_examples():
    print("\n" + "=" * 50)
    print("COMPLEXITY EXAMPLES")
    print("=" * 50)
    
    # O(1) Examples
    print("\nO(1) - Constant Time:")
    print("• arr[0] - accessing first element")
    print("• len(arr) - getting length")  
    print("• dict[key] - hash table lookup")
    print("• set.add(item) - adding to set")
    
    # O(n) Examples
    print("\nO(n) - Linear Time:")
    print("• for item in arr - loop through all")
    print("• sum(arr) - add all elements")
    print("• max(arr) - find maximum")
    print("• item in list - search in list")
    
    # O(n²) Examples  
    print("\nO(n²) - Quadratic Time:")
    print("• Nested loops over same array")
    print("• Bubble sort algorithm")
    print("• Compare every pair of elements")
    
    # Other complexities
    print("\nOther Common Complexities:")
    print("• O(log n) - Binary search")
    print("• O(n log n) - Efficient sorting (merge sort)")
    print("• O(2ⁿ) - Exponential (very slow!)")

def practical_examples():
    print("\n" + "=" * 50)
    print("PRACTICAL EXAMPLES")
    print("=" * 50)
    
    # Contains Duplicate examples
    print("\nContains Duplicate Problem:")
    
    print("\n1. Brute Force - O(n²):")
    print("def containsDuplicate(nums):")
    print("    for i in range(len(nums)):")
    print("        for j in range(i+1, len(nums)):")
    print("            if nums[i] == nums[j]:")
    print("                return True")
    print("    return False")
    print("→ Compares every pair: n² operations")
    
    print("\n2. Using Set - O(n):")
    print("def containsDuplicate(nums):")
    print("    seen = set()")
    print("    for num in nums:")
    print("        if num in seen:")
    print("            return True")
    print("        seen.add(num)")
    print("    return False")
    print("→ One pass through array: n operations")
    
    print("\n3. Using Sort - O(n log n):")
    print("def containsDuplicate(nums):")
    print("    nums.sort()")
    print("    for i in range(1, len(nums)):")
    print("        if nums[i] == nums[i-1]:")
    print("            return True")
    print("    return False")
    print("→ Sort takes n log n, then one pass")

def growth_comparison():
    print("\n" + "=" * 50)
    print("HOW ALGORITHMS SCALE")
    print("=" * 50)
    
    print("Input Size | O(1) | O(n) | O(n²) | O(2ⁿ)")
    print("-" * 45)
    
    for n in [1, 10, 100, 1000]:
        o1 = 1
        on = n  
        on2 = n * n
        o2n = 2 ** n if n <= 20 else "∞"
        
        print(f"{n:10} | {o1:4} | {on:4} | {on2:5} | {o2n}")

if __name__ == "__main__":
    demonstrate_big_o()
    complexity_examples()
    practical_examples()
    growth_comparison()