# NeetCode Roadmap Progress Tracker

**Progress Summary:** 7/150 (5%) Complete | Easy: 7/36 (19%) | Medium: 0/85 | Hard: 0/29

**Phase 1 Progress:** 7/36 Easy Problems Complete (19%)

**Strategy:** Complete ALL Easy problems first across all patterns, then tackle Medium/Hard

---

## 1. Arrays & Hashing (9 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 217: Contains Duplicate | **Pattern:** Hash set for O(1) lookups<br>**Steps:** Create seen=set(); Loop nums: if num in seen→return True; seen.add(num); Return False |
| ✅ | Easy | LC 242: Valid Anagram | **Pattern:** Frequency counting with hash maps<br>**Steps:** Check len(s)!=len(t)→False; Build hash_s & hash_t counting chars; Return hash_s==hash_t |
| ✅ | Easy | LC 1: Two Sum | **Pattern:** Hash map for complement lookups<br>**Steps:** Create hash={}; Loop i,num: complement=target-num; If complement in hash→return [hash[complement],i]; hash[num]=i |
| ☐ | Medium | LC 49: Group Anagrams | |
| ☐ | Medium | LC 347: Top K Frequent Elements | |
| ☐ | Medium | LC 238: Product of Array Except Self | |
| ☐ | Medium | LC 36: Valid Sudoku | |
| ☐ | Medium | LC 128: Longest Consecutive Sequence | |
| ☐ | Hard | LC 41: First Missing Positive | |

---

## 2. Two Pointers (5 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 125: Valid Palindrome | **Pattern:** Two pointers from ends moving inward<br>**Steps:** Clean string: ''.join(c.lower() for c in s if c.isalnum()); l=0, r=len-1; While l<r: if s[l]≠s[r]→False; l++, r--; Return True |
| ☐ | Medium | LC 167: Two Sum II - Input Array Is Sorted | |
| ☐ | Medium | LC 15: 3Sum | |
| ☐ | Medium | LC 11: Container With Most Water | |
| ☐ | Hard | LC 42: Trapping Rain Water | |

---

## 3. Sliding Window (6 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 121: Best Time to Buy and Sell Stock | **Pattern:** Track minimum and maximum profit in one pass<br>**Steps:** min_price=prices[0], max_profit=0; Loop i=1 to n: profit=prices[i]-min_price; max_profit=max(max_profit,profit); min_price=min(min_price,prices[i]) |
| ☐ | Medium | LC 3: Longest Substring Without Repeating Characters | |
| ☐ | Medium | LC 424: Longest Repeating Character Replacement | |
| ☐ | Medium | LC 567: Permutation in String | |
| ☐ | Hard | LC 76: Minimum Window Substring | |
| ☐ | Hard | LC 239: Sliding Window Maximum | |

---

## 4. Stack (7 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 20: Valid Parentheses | **Pattern:** Stack for matching pairs<br>**Steps:** Create hash={')':'(', '}':'{', ']':'['}; stack=[]; Loop char: if closing→check stack.pop()==hash[char]; else→stack.append(char); Return len(stack)==0 |
| ☐ | Medium | LC 155: Min Stack | |
| ☐ | Medium | LC 150: Evaluate Reverse Polish Notation | |
| ☐ | Medium | LC 22: Generate Parentheses | |
| ☐ | Medium | LC 739: Daily Temperatures | |
| ☐ | Medium | LC 853: Car Fleet | |
| ☐ | Hard | LC 84: Largest Rectangle in Histogram | |

---

## 5. Binary Search (7 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 704: Binary Search | **Pattern:** Divide and conquer on sorted array<br>**Steps:** l=0, r=len-1; While l<=r: mid=(l+r)//2; If nums[mid]<target→l=mid+1; elif nums[mid]>target→r=mid-1; else→return mid; Return -1 |
| ☐ | Medium | LC 74: Search a 2D Matrix | |
| ☐ | Medium | LC 875: Koko Eating Bananas | |
| ☐ | Medium | LC 153: Find Minimum in Rotated Sorted Array | |
| ☐ | Medium | LC 33: Search in Rotated Sorted Array | |
| ☐ | Medium | LC 981: Time Based Key-Value Store | |
| ☐ | Hard | LC 4: Median of Two Sorted Arrays | |

---

## 6. Linked List (11 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 206: Reverse Linked List | |
| ☐ | Easy | LC 21: Merge Two Sorted Lists | |
| ☐ | Medium | LC 143: Reorder List | |
| ☐ | Medium | LC 19: Remove Nth Node From End of List | |
| ☐ | Medium | LC 138: Copy List with Random Pointer | |
| ☐ | Medium | LC 2: Add Two Numbers | |
| ☐ | Medium | LC 141: Linked List Cycle | |
| ☐ | Medium | LC 287: Find the Duplicate Number | |
| ☐ | Medium | LC 146: LRU Cache | |
| ☐ | Hard | LC 25: Reverse Nodes in k-Group | |
| ☐ | Hard | LC 23: Merge k Sorted Lists | |

---

## 7. Trees (15 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 226: Invert Binary Tree | |
| ☐ | Easy | LC 104: Maximum Depth of Binary Tree | |
| ☐ | Easy | LC 543: Diameter of Binary Tree | |
| ☐ | Easy | LC 110: Balanced Binary Tree | |
| ☐ | Easy | LC 100: Same Tree | |
| ☐ | Easy | LC 572: Subtree of Another Tree | |
| ☐ | Easy | LC 235: Lowest Common Ancestor of a Binary Search Tree | |
| ☐ | Medium | LC 102: Binary Tree Level Order Traversal | |
| ☐ | Medium | LC 199: Binary Tree Right Side View | |
| ☐ | Medium | LC 1448: Count Good Nodes in Binary Tree | |
| ☐ | Medium | LC 98: Validate Binary Search Tree | |
| ☐ | Medium | LC 230: Kth Smallest Element in a BST | |
| ☐ | Medium | LC 105: Construct Binary Tree from Preorder and Inorder | |
| ☐ | Hard | LC 124: Binary Tree Maximum Path Sum | |
| ☐ | Hard | LC 297: Serialize and Deserialize Binary Tree | |

---

## 8. Tries (3 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Medium | LC 208: Implement Trie (Prefix Tree) | |
| ☐ | Medium | LC 211: Design Add and Search Words Data Structure | |
| ☐ | Hard | LC 212: Word Search II | |

---

## 9. Heap / Priority Queue (7 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 703: Kth Largest Element in a Stream | |
| ☐ | Medium | LC 1046: Last Stone Weight | |
| ☐ | Medium | LC 973: K Closest Points to Origin | |
| ☐ | Medium | LC 215: Kth Largest Element in an Array | |
| ☐ | Medium | LC 621: Task Scheduler | |
| ☐ | Medium | LC 355: Design Twitter | |
| ☐ | Hard | LC 295: Find Median from Data Stream | |

---

## 10. Backtracking (9 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Medium | LC 78: Subsets | |
| ☐ | Medium | LC 39: Combination Sum | |
| ☐ | Medium | LC 46: Permutations | |
| ☐ | Medium | LC 90: Subsets II | |
| ☐ | Medium | LC 40: Combination Sum II | |
| ☐ | Medium | LC 79: Word Search | |
| ☐ | Medium | LC 131: Palindrome Partitioning | |
| ☐ | Medium | LC 17: Letter Combinations of a Phone Number | |
| ☐ | Hard | LC 51: N-Queens | |

---

## 11. Graphs (13 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Medium | LC 200: Number of Islands | |
| ☐ | Medium | LC 133: Clone Graph | |
| ☐ | Medium | LC 695: Max Area of Island | |
| ☐ | Medium | LC 417: Pacific Atlantic Water Flow | |
| ☐ | Medium | LC 130: Surrounded Regions | |
| ☐ | Medium | LC 994: Rotting Oranges | |
| ☐ | Medium | LC 207: Course Schedule | |
| ☐ | Medium | LC 210: Course Schedule II | |
| ☐ | Medium | LC 684: Redundant Connection | |
| ☐ | Medium | LC 261: Graph Valid Tree | |
| ☐ | Medium | LC 323: Number of Connected Components in an Undirected Graph | |
| ☐ | Hard | LC 269: Alien Dictionary | |
| ☐ | Hard | LC 787: Cheapest Flights Within K Stops | |

---

## 12. Advanced Graphs (6 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Hard | LC 332: Reconstruct Itinerary | |
| ☐ | Hard | LC 1584: Min Cost to Connect All Points | |
| ☐ | Hard | LC 743: Network Delay Time | |
| ☐ | Hard | LC 778: Swim in Rising Water | |
| ☐ | Hard | LC 1135: Connecting Cities With Minimum Cost | |
| ☐ | Hard | LC 269: Alien Dictionary | |

---

## 13. 1-D Dynamic Programming (12 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 70: Climbing Stairs | |
| ☐ | Easy | LC 746: Min Cost Climbing Stairs | |
| ☐ | Medium | LC 198: House Robber | |
| ☐ | Medium | LC 213: House Robber II | |
| ☐ | Medium | LC 5: Longest Palindromic Substring | |
| ☐ | Medium | LC 647: Palindromic Substrings | |
| ☐ | Medium | LC 91: Decode Ways | |
| ☐ | Medium | LC 322: Coin Change | |
| ☐ | Medium | LC 152: Maximum Product Subarray | |
| ☐ | Medium | LC 139: Word Break | |
| ☐ | Medium | LC 300: Longest Increasing Subsequence | |
| ☐ | Medium | LC 416: Partition Equal Subset Sum | |

---

## 14. 2-D Dynamic Programming (11 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Medium | LC 62: Unique Paths | |
| ☐ | Medium | LC 1143: Longest Common Subsequence | |
| ☐ | Medium | LC 309: Best Time to Buy and Sell Stock with Cooldown | |
| ☐ | Medium | LC 518: Coin Change II | |
| ☐ | Medium | LC 494: Target Sum | |
| ☐ | Medium | LC 97: Interleaving String | |
| ☐ | Medium | LC 329: Longest Increasing Path in a Matrix | |
| ☐ | Medium | LC 115: Distinct Subsequences | |
| ☐ | Hard | LC 72: Edit Distance | |
| ☐ | Hard | LC 312: Burst Balloons | |
| ☐ | Hard | LC 10: Regular Expression Matching | |

---

## 15. Greedy (8 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 53: Maximum Subarray | |
| ☐ | Medium | LC 55: Jump Game | |
| ☐ | Medium | LC 45: Jump Game II | |
| ☐ | Medium | LC 134: Gas Station | |
| ☐ | Medium | LC 846: Hand of Straights | |
| ☐ | Medium | LC 678: Valid Parenthesis String | |
| ☐ | Medium | LC 763: Partition Labels | |
| ☐ | Hard | LC 968: Binary Tree Cameras | |

---

## 16. Intervals (6 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Medium | LC 57: Insert Interval | |
| ☐ | Medium | LC 56: Merge Intervals | |
| ☐ | Medium | LC 435: Non-overlapping Intervals | |
| ☐ | Medium | LC 252: Meeting Rooms | |
| ☐ | Medium | LC 253: Meeting Rooms II | |
| ☐ | Hard | LC 1851: Minimum Interval to Include Each Query | |

---

## 17. Math & Geometry (8 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 202: Happy Number | |
| ☐ | Easy | LC 66: Plus One | |
| ☐ | Medium | LC 172: Factorial Trailing Zeroes | |
| ☐ | Medium | LC 43: Multiply Strings | |
| ☐ | Medium | LC 2013: Detect Squares | |
| ☐ | Medium | LC 54: Spiral Matrix | |
| ☐ | Medium | LC 73: Set Matrix Zeroes | |
| ☐ | Hard | LC 149: Max Points on a Line | |

---

## 18. Bit Manipulation (7 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 136: Single Number | |
| ☐ | Easy | LC 191: Number of 1 Bits | |
| ☐ | Easy | LC 338: Counting Bits | |
| ☐ | Easy | LC 190: Reverse Bits | |
| ☐ | Easy | LC 268: Missing Number | |
| ☐ | Medium | LC 371: Sum of Two Integers | |
| ☐ | Medium | LC 7: Reverse Integer | |

---

## Easy Problems Priority List (36 total)

**Phase 1: Complete these first across all patterns**

1. **Arrays & Hashing (3):** Contains Duplicate, Valid Anagram, Two Sum
2. **Two Pointers (1):** Valid Palindrome  
3. **Sliding Window (1):** Best Time to Buy and Sell Stock
4. **Stack (1):** Valid Parentheses
5. **Binary Search (1):** Binary Search
6. **Linked List (2):** Reverse Linked List, Merge Two Sorted Lists
7. **Trees (7):** Invert Binary Tree, Maximum Depth, Diameter, Balanced Tree, Same Tree, Subtree, LCA of BST
8. **Heap (1):** Kth Largest Element in a Stream
9. **1-D DP (2):** Climbing Stairs, Min Cost Climbing Stairs
10. **Greedy (1):** Maximum Subarray
11. **Math & Geometry (2):** Happy Number, Plus One
12. **Bit Manipulation (5):** Single Number, Number of 1 Bits, Counting Bits, Reverse Bits, Missing Number

---

## Notes Section

**Key Patterns Learned:**

**Common Mistakes to Avoid:**

**Next Focus Areas:**
- Complete all 36 easy problems first
- Then tackle medium problems pattern by pattern
- Save hard problems for last

**NeetCode Video Links:**
- Add links to specific videos as you complete problems