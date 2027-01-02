class Solution:
    def secondHighest(self, s: str) -> int:
        numeric = []
        for i in range(len(s)):
            if s[i].isnumeric():
                if s[i] not in numeric:
                    numeric.append(s[i])
        
        if len(numeric)<2:
            return -1
        
        numeric.sort()
        return int(numeric[-2])