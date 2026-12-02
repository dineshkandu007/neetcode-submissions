class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:

        # If pattern p is longer than s,
        # no anagram substring is possible
        if len(p) > len(s):
            return []

        # pCount = frequency map of characters in p
        # sCount = frequency map of current window in s
        pCount, sCount = {}, {}

        # Build:
        # 1. frequency map for p
        # 2. frequency map for the first window of s
        #
        # Window size is always len(p)
        for i in range(len(p)):

            # Count character in p
            pCount[p[i]] = 1 + pCount.get(p[i], 0)

            # Count character in first window of s
            sCount[s[i]] = 1 + sCount.get(s[i], 0)

        # Check the first window separately
        #
        # Example:
        # s = "cbaebabacd"
        # p = "abc"
        #
        # first window = "cba"
        #
        # sCount = {'c':1, 'b':1, 'a':1}
        # pCount = {'a':1, 'b':1, 'c':1}
        #
        # They are equal, so index 0 is an answer
        res = [0] if sCount == pCount else []

        # Left pointer of sliding window
        l = 0

        # Start right pointer after the first window
        #
        # If len(p) = 3,
        # first window already used indexes 0,1,2
        # so r starts from index 3
        for r in range(len(p), len(s)):

            # Add the new right-side character
            #
            # Example:
            #
            # [c b a] e
            #         ^
            #         r
            #
            # Add 'e' to sCount
            sCount[s[r]] = 1 + sCount.get(s[r], 0)

            # Remove the old left-side character
            #
            # [c b a] e
            #  ^
            #  l
            #
            # 'c' is leaving the window
            sCount[s[l]] -= 1

            # If character count becomes 0,
            # remove it completely from dictionary
            #
            # Important because:
            #
            # {'a':1, 'b':1, 'c':0}
            #
            # is NOT equal to:
            #
            # {'a':1, 'b':1}
            if sCount[s[l]] == 0:
                sCount.pop(s[l])

            # Move left pointer forward
            #
            # Old window:
            # [c b a]
            #
            # New window:
            #   [b a e]
            l += 1

            # If current window has exactly the same
            # character frequencies as p,
            # current window is an anagram
            if sCount == pCount:

                # l is the starting index
                # of the current window
                res.append(l)

        # Return all starting indexes
        return res