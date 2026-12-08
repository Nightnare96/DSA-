
class Solution:
    def longestPalindrome(self, s: str) -> int:

        freq = {}

        # Count frequency of each character
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        count = 0
        odd_found = False

        for ch in freq:
            if freq[ch] % 2 == 0:
                count += freq[ch]
            else:
                count += freq[ch] - 1
                odd_found = True

        if odd_found:
            count += 1

        return count
