class Solution:
    def reverseString(self, s: List[str]) -> None:
        
        # now lets try some brute force approach

        temp = []
        n = len(s)
        for i in range(n-1,-1,-1):

            temp.append(s[i])

        for i in range(n):

            s[i] = temp[i]
        