# LeetCode Progress Tracker - Printable Version

**Progress Summary:** 22/81 (27%) Complete | Easy: 22/27 | Medium: 0/27 | Hard: 0/27

---

## 1. Arrays & Hashing (3/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 1: Two Sum | **Pattern:** Hash map for O(1) complement lookup<br>**Steps:** Create seen={}; Loop i,num: complement=target-num; If complement in seen→return [seen[complement],i]; seen[num]=i |
| ✅ | Easy | LC 217: Contains Duplicate | **Pattern:** Set to track seen elements<br>**Steps:** Create seen=set(); Loop through nums: if num in seen→return True; seen.add(num); Return False |
| ✅ | Easy | LC 387: First Unique Character | **Pattern:** Frequency count with hash map<br>**Steps:** Count freq with Counter(s); Loop i,char: if freq[char]==1→return i; Return -1 |
| ☐ | Medium | LC 49: Group Anagrams | |
| ☐ | Medium | LC 238: Product of Array Except Self | |
| ☐ | Medium | LC 560: Subarray Sum Equals K | |
| ☐ | Hard | LC 239: Sliding Window Maximum | |
| ☐ | Hard | LC 41: First Missing Positive | |
| ☐ | Hard | LC 128: Longest Consecutive Sequence | |

---

## 2. Strings & Sliding Window (3/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 14: Longest Common Prefix | **Pattern:** Compare characters vertically<br>**Steps:** Loop i from 0 to len(strs[0]); Loop each string: if i≥len(s) or s[i]≠strs[0][i]→return strs[0][:i]; Return strs[0] |
| ✅ | Easy | LC 242: Valid Anagram | **Pattern:** Character frequency comparison<br>**Steps:** Return Counter(s)==Counter(t) OR sort(s)==sort(t) |
| ✅ | Easy | LC 125: Valid Palindrome | **Pattern:** Two pointers from ends<br>**Steps:** Clean string: ''.join(c.lower() for c in s if c.isalnum()); left=0, right=len-1; While left<right: if s[left]≠s[right]→return False; left++, right--; Return True |
| ☐ | Medium | LC 3: Longest Substring Without Repeating | |
| ☐ | Medium | LC 567: Permutation in String | |
| ☐ | Medium | LC 76: Minimum Window Substring | |
| ☐ | Hard | LC 30: Substring with Concatenation of All Words | |
| ☐ | Hard | LC 68: Text Justification | |
| ☐ | Hard | LC 10: Regular Expression Matching | |

---

## 3. Sorting & Greedy (3/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 252: Meeting Rooms | *Sort by start time, check overlaps* |
| ✅ | Easy | LC 455: Assign Cookies | *Sort both arrays, greedy matching* |
| ✅ | Easy | LC 122: Best Time to Buy and Sell Stock II | *Buy low, sell high on every upturn* |
| ☐ | Medium | LC 56: Merge Intervals | |
| ☐ | Medium | LC 435: Non-overlapping Intervals | |
| ☐ | Medium | LC 179: Largest Number | |
| ☐ | Hard | LC 135: Candy | |
| ☐ | Hard | LC 1235: Maximum Profit in Job Scheduling | |
| ☐ | Hard | LC 630: Course Schedule III | |

---

## 4. Binary Search / Search Patterns (3/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 704: Binary Search | *Classic left/right pointer template* |
| ✅ | Easy | LC 278: First Bad Version | *Binary search for first occurrence* |
| ✅ | Easy | LC 35: Search Insert Position | *Binary search with insertion logic* |
| ☐ | Medium | LC 33: Search in Rotated Sorted Array | |
| ☐ | Medium | LC 153: Find Minimum in Rotated Sorted Array | |
| ☐ | Medium | LC 875: Koko Eating Bananas | |
| ☐ | Hard | LC 4: Median of Two Sorted Arrays | |
| ☐ | Hard | LC 354: Russian Doll Envelopes | |
| ☐ | Hard | LC 410: Split Array Largest Sum | |

---

## 5. Linked List (3/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 206: Reverse Linked List | *Iterative: prev, curr, next pointers* |
| ✅ | Easy | LC 141: Linked List Cycle | *Floyd's cycle detection (fast/slow)* |
| ✅ | Easy | LC 21: Merge Two Sorted Lists | *Two pointers, compare and link* |
| ☐ | Medium | LC 19: Remove Nth Node From End | |
| ☐ | Medium | LC 138: Copy List with Random Pointer | |
| ☐ | Medium | LC 146: LRU Cache | |
| ☐ | Hard | LC 25: Reverse Nodes in k-Group | |
| ☐ | Hard | LC 23: Merge k Sorted Lists | |
| ☐ | Hard | LC 432: All O`one Data Structure | |

---

## 6. Stacks / Queues (3/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 20: Valid Parentheses | *Stack to match opening/closing pairs* |
| ✅ | Easy | LC 232: Implement Queue using Stacks | *Two stacks: input and output* |
| ✅ | Easy | LC 225: Implement Stack using Queues | *One queue, rotate on push* |
| ☐ | Medium | LC 155: Min Stack | |
| ☐ | Medium | LC 739: Daily Temperatures | |
| ☐ | Medium | LC 150: Evaluate Reverse Polish Notation | |
| ☐ | Hard | LC 84: Largest Rectangle in Histogram | |
| ☐ | Hard | LC 85: Maximal Rectangle | |
| ☐ | Hard | LC 224: Basic Calculator | |

---

## 7. Trees & Graphs (3/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 104: Maximum Depth of Binary Tree | *Recursive: 1 + max(left, right)* |
| ✅ | Easy | LC 101: Symmetric Tree | *Compare left subtree with right mirror* |
| ✅ | Easy | LC 112: Path Sum | *DFS with running sum* |
| ☐ | Medium | LC 102: Binary Tree Level Order Traversal | |
| ☐ | Medium | LC 200: Number of Islands | |
| ☐ | Medium | LC 133: Clone Graph | |
| ☐ | Hard | LC 124: Binary Tree Maximum Path Sum | |
| ☐ | Hard | LC 297: Serialize and Deserialize Binary Tree | |
| ☐ | Hard | LC 329: Longest Increasing Path in a Matrix | |

---

## 8. Dynamic Programming (1/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 70: Climbing Stairs | **Pattern:** Fibonacci: ways(n) = ways(n-1) + ways(n-2)<br>**Steps:** Base case n≤2→return n; Create prev1=2, prev2=1; Loop i=3 to n: current=prev1+prev2, prev2=prev1, prev1=current; Return prev1 |
| ☐ | Easy | LC 198: House Robber | |
| ☐ | Easy | LC 303: Range Sum Query - Immutable | |
| ☐ | Medium | LC 322: Coin Change | |
| ☐ | Medium | LC 1143: Longest Common Subsequence | |
| ☐ | Medium | LC 518: Coin Change II | |
| ☐ | Hard | LC 72: Edit Distance | |
| ☐ | Hard | LC 312: Burst Balloons | |
| ☐ | Hard | LC 887: Super Egg Drop | |

---

## 9. Math / Implementation (0/9 Complete)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 66: Plus One | |
| ☐ | Easy | LC 202: Happy Number | |
| ☐ | Easy | LC 9: Palindrome Number | |
| ☐ | Medium | LC 54: Spiral Matrix | |
| ☐ | Medium | LC 43: Multiply Strings | |
| ☐ | Medium | LC 29: Divide Two Integers | |
| ☐ | Hard | LC 149: Max Points on a Line | |
| ☐ | Hard | LC 233: Number of Digit One | |
| ☐ | Hard | LC 273: Integer to English Words | |

---

## Notes Section
_Use this space for additional notes, patterns, or insights:_

**Key DP Patterns Learned:**
- Fibonacci: f(n) = f(n-1) + f(n-2)
- Choice: max(take + f(n-2), skip + f(n-1))
- Prefix: precompute partial results

**Common Mistakes to Avoid:**
- 

**Next Focus Areas:**
- Complete remaining DP easy problems
- Complete Math/Implementation easy problems