class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_to_t = {}
        t_to_s = {}

        for ch_s, ch_t in zip(s, t):
            # Check forward mapping (s -> t)
            if ch_s in s_to_t and s_to_t[ch_s] != ch_t:
                return False

            # Check reverse mapping (t -> s) to prevent collisions
            if ch_t in t_to_s and t_to_s[ch_t] != ch_s:
                return False

            s_to_t[ch_s] = ch_t
            t_to_s[ch_t] = ch_s

        return True