class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l, r = 0, 0
        max_length = 0
        seen = set()

        while l <= r and r < len(s):
            if s[r] in seen:
                seen.remove(s[l])
                l += 1
            else:
                seen.add(s[r])
                r += 1

            if len(seen) > max_length:
                max_length = len(seen)
            # zxyzxyz
            # bactzc
        return max_length