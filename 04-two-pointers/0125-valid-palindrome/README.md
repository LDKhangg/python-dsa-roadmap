# 0125. Valid Palindrome

- **Difficulty:** Easy
- **Source:** [LeetCode 125](https://leetcode.com/problems/valid-palindrome/)

## Restatement

Return whether a string reads the same forward and backward after ignoring
non-alphanumeric characters and case.

## Examples

```text
"A man, a plan, a canal: Panama" -> True
"race a car" -> False
" " -> True
```

## Approach

Place one pointer at each end. Move the left pointer past non-alphanumeric
characters and do the same from the right. Compare lowercase characters; a mismatch
returns `False`. Move both pointers inward until they cross.

## Correctness

At every comparison, both pointers identify the next meaningful characters from their
respective ends. If they differ ignoring case, the normalized string cannot be a
palindrome. If they match, removing both characters leaves the same question for the
remaining interior. The loop checks every mirrored pair, so reaching the center proves
the normalized string is a palindrome.

## Complexity

`O(n)` time and `O(1)` auxiliary space using two pointers.

## Edge Cases

- An empty string or a string with no alphanumeric characters is valid.
- Single characters are valid.
- Punctuation may appear between meaningful characters.
- `isalnum` handles Unicode alphanumeric characters consistently with Python.

## Lessons

- Normalize logically while scanning instead of allocating a second string.
- Keep pointer movement and comparison as separate invariant-preserving steps.
- Empty normalized input is a valid palindrome.
