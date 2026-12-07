class Solution:
    def firstUniqChar(self, s: str) -> int:
        n = len(s)
        firstUniqChar ={}
        for i in range (n):
            firstUniqChar[s[i]] = firstUniqChar.get(s[i],0) + 1

        for i in range (n):
            if  firstUniqChar[s[i]] == 1:
                return i

        return -1
            
        