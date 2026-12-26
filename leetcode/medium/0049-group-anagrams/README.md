# Group Anagrams

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

 

Original
Python3
 **Example 1:** 

 **Input:** strs = ["eat","tea","tan","ate","nat","bat"]

 **Output:** [["bat"],["nat","tan"],["ate","eat","tea"]]

 **Explanation:** 

- There is no string in strs that can be rearranged to form `"bat"`.
- The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.
- The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.

 **Example 2:** 

 **Input:** strs = [""]

 **Output:** [[""]]

 **Example 3:** 

 **Input:** strs = ["a"]

 **Output:** [["a"]]

 

 **Constraints:** 

- `1 <= strs.length <= 104`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 12 ms (beats 74.08%)  
**Memory:** 22.7 MB (beats 37.94%)  
**Submitted:** 2026-12-26T15:38:46.821Z  

```py
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        anagram_map = defaultdict(list)
        result= []

        for s in strs:
            sorted_s = tuple(sorted(s))
            anagram_map[sorted_s].append(s)

        for value in anagram_map.values():
            result.append(value)
        return result
```

---

[View on LeetCode](https://leetcode.com/problems/group-anagrams/)