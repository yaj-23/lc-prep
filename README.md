# LeetCode Preparation

Python solutions organized by problem-solving pattern. The goal is to build independent problem-solving ability, retain learned patterns, and understand time and space complexity before moving to new topics.

## Progress

- 18 distinct problems studied (11 arrays/hashing, 7 two pointers).
- 15 solution files backfilled from study sessions.
- 3 source files pending verification.
- Arrays and hashing reinforcement: Valid Sudoku and Group Anagrams reattempted.
- Post-break revision: 6 of 6 problems completed, 61 minutes of initial solving time.

### Arrays & Hashing

| # | Problem | Solution | Time | Extra space | Status |
|---|---|---|---|---|---|
| 217 | Contains Duplicate | [Python](arrays-and-hashing/0217_contains_duplicate.py) | O(n) | O(n) | Retained |
| 1 | Two Sum | [Python](arrays-and-hashing/0001_two_sum.py) | O(n) | O(n) | Retained; lookup refined |
| 169 | Majority Element | [Python](arrays-and-hashing/0169_majority_element.py) | O(n) | O(n) | Completed |
| 242 | Valid Anagram | Pending source | O(n+m) | O(k) | Completed; source pending |
| 383 | Ransom Note | Pending source | O(n+m) | O(k) | Completed; source pending |
| 205 | Isomorphic Strings | [Python](arrays-and-hashing/0205_isomorphic_strings.py) | O(n) | O(k) | Completed |
| 219 | Contains Duplicate II | [Python](arrays-and-hashing/0219_contains_duplicate_ii.py) | O(n) | O(n) | Completed |
| 49 | Group Anagrams | [Python](arrays-and-hashing/0049_group_anagrams.py) | O(n(m+1)) | O(n) | Independent reattempt |
| 347 | Top K Frequent Elements | [Python](arrays-and-hashing/0347_top_k_frequent_elements.py) | O(n + u log u) | O(u) | Completed; sorting approach |
| 128 | Longest Consecutive Sequence | Pending corrected source | O(n) target | O(n) target | Reattempt pending |
| 36 | Valid Sudoku | [Python](arrays-and-hashing/0036_valid_sudoku.py) | O(1)* | O(1)* | Independent reattempt |

Hash operation bounds are average-case. For Group Anagrams, n is the number of words, m is maximum word length, and the alphabet is fixed; space includes grouping storage and references, not copies of strings. For frequency and mapping problems, k is the number of distinct characters, and u is the number of distinct integers. *Sudoku is fixed at 9×9; a generalized n×n version uses O(n²) time and space.

### Two Pointers

| # | Problem | Solution | Time | Extra space | Status |
|---|---|---|---|---|---|
| 125 | Valid Palindrome | [Python](two-pointers/0125_valid_palindrome.py) | O(n) | O(1) | Completed; syntax refresher |
| 167 | Two Sum II | [Python](two-pointers/0167_two_sum_ii.py) | O(n) | O(1) | Retained |
| 26 | Remove Duplicates from Sorted Array | [Python](two-pointers/0026_remove_duplicates.py) | O(n) | O(1) | Original optimal solution; optimization refreshed |
| 27 | Remove Element | [Python](two-pointers/0027_remove_element.py) | O(n) | O(1) | Completed |
| 283 | Move Zeroes | [Python](two-pointers/0283_move_zeroes.py) | O(n) | O(1) | Retained; 15-minute reattempt, optimized |
| 11 | Container With Most Water | [Python](two-pointers/0011_container_with_most_water.py) | O(n) | O(1) | Completed |
| 15 | 3Sum | [Python](two-pointers/0015_three_sum.py) | O(n²) | O(n)* | Completed |

*3Sum auxiliary space accounts for Python sorting, excluding returned triplets.

## Post-break revision — December 10–11, 2026

| Problem | Initial solve time | Retention |
|---|---:|---|
| Contains Duplicate | 6 min | Retained |
| Two Sum | 7 min | Retained; dictionary lookup refined |
| Valid Palindrome | 15 min | Algorithm retained; Python syntax friction |
| Two Sum II | 9 min | Independent, optimal |
| Remove Duplicates | 9 min | Retained; space optimization refreshed |
| Move Zeroes | 15 min | Retained; redundant counter and temporary writes removed |

Total: 61 minutes, excluding subsequent review and optimization.

## Roadmap

- [x] Initial arrays, hash maps and sets coverage
- [x] Initial two pointers coverage
- [x] Reattempt Valid Sudoku
- [x] Reattempt Group Anagrams
- [x] Finish post-break revision: Move Zeroes
- [ ] Reattempt Longest Consecutive Sequence
- [ ] 349 — Intersection of Two Arrays
- [ ] 290 — Word Pattern
- [ ] 560 — Subarray Sum Equals K
- [ ] Two pointers reinforcement (977 — Squares of a Sorted Array; 75 — Sort Colors)
- [ ] Sliding Window (121, 3, 424, 567)
- [ ] Stacks, binary search, linked lists, trees, heaps, graphs, intervals, backtracking, greedy and dynamic programming

## Source notes

Backfilled solutions preserve the learner's algorithms and variable names, with debug output removed and some comments condensed. Two Sum incorporates the learner's explicitly identified dictionary-lookup improvement. Move Zeroes has been updated with the learner's December 11 reattempt, with debug output removed. 3Sum incorporates the corrections discussed in the study sessions; its complete final submitted version was not available verbatim. Valid Anagram, Ransom Note and the corrected Longest Consecutive Sequence are not included until the original source can be verified. No LeetCode submissions or test results were independently retrieved during this backfill.
