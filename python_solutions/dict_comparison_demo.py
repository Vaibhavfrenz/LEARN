def demonstrate_dict_comparison():
    print("Dictionary Comparison Demo")
    print("=" * 30)
    
    # Example 1: Identical dictionaries
    dict1 = {'a': 2, 'b': 1}
    dict2 = {'a': 2, 'b': 1}
    print(f"dict1 = {dict1}")
    print(f"dict2 = {dict2}")
    print(f"dict1 == dict2: {dict1 == dict2}")
    print()
    
    # Example 2: Same keys, different values
    dict3 = {'a': 2, 'b': 1}
    dict4 = {'a': 3, 'b': 1}  # Different value for 'a'
    print(f"dict3 = {dict3}")
    print(f"dict4 = {dict4}")
    print(f"dict3 == dict4: {dict3 == dict4}")
    print()
    
    # Example 3: Different keys
    dict5 = {'a': 2, 'b': 1}
    dict6 = {'a': 2, 'c': 1}  # 'c' instead of 'b'
    print(f"dict5 = {dict5}")
    print(f"dict6 = {dict6}")
    print(f"dict5 == dict6: {dict5 == dict6}")
    print()
    
    # Example 4: Order doesn't matter
    dict7 = {'a': 2, 'b': 1, 'c': 3}
    dict8 = {'c': 3, 'a': 2, 'b': 1}  # Same content, different order
    print(f"dict7 = {dict7}")
    print(f"dict8 = {dict8}")
    print(f"dict7 == dict8: {dict7 == dict8}")
    print()

def trace_anagram_example():
    print("Tracing Your Anagram Solution")
    print("=" * 35)
    
    s = "anagram"
    t = "nagaram"
    
    print(f"s = '{s}'")
    print(f"t = '{t}'")
    print()
    
    # Build hash_s
    hash_s = {}
    print("Building hash_s:")
    for i, char in enumerate(s):
        if char in hash_s:
            hash_s[char] += 1
        else:
            hash_s[char] = 1
        print(f"  After '{char}': {hash_s}")
    
    print()
    
    # Build hash_t  
    hash_t = {}
    print("Building hash_t:")
    for i, char in enumerate(t):
        if char in hash_t:
            hash_t[char] += 1
        else:
            hash_t[char] = 1
        print(f"  After '{char}': {hash_t}")
    
    print()
    print(f"Final comparison:")
    print(f"hash_s = {hash_s}")
    print(f"hash_t = {hash_t}")
    print(f"hash_s == hash_t: {hash_s == hash_t}")

def test_non_anagram():
    print("\n" + "=" * 35)
    print("Testing Non-Anagram Example")
    print("=" * 35)
    
    s = "rat"
    t = "car"
    
    print(f"s = '{s}'")
    print(f"t = '{t}'")
    
    # Build frequency maps
    hash_s = {}
    for char in s:
        hash_s[char] = hash_s.get(char, 0) + 1
    
    hash_t = {}
    for char in t:
        hash_t[char] = hash_t.get(char, 0) + 1
    
    print(f"hash_s = {hash_s}")
    print(f"hash_t = {hash_t}")
    print(f"hash_s == hash_t: {hash_s == hash_t}")
    print("Different keys: 'r' vs 'c', so not equal!")

if __name__ == "__main__":
    demonstrate_dict_comparison()
    trace_anagram_example()
    test_non_anagram()