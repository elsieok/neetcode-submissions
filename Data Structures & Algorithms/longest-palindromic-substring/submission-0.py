class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLen = float("-infinity")
        n = len(s)
        for i in range(n):
            ptr1 = ptr2 = i
            ptr3 = i + 1
            while 0 <= ptr1 and ptr2 < n :
                if s[ptr1] == s[ptr2]:
                    currLen = ptr2 - ptr1 + 1
                    if currLen > resLen:
                        resLen = currLen
                        res = s[ptr1:ptr2+1]
                else:
                    break
                ptr1 -= 1
                ptr2 += 1
            ptr1 = i
            while 0 <= ptr1 and ptr3 < n:
                if s[ptr1] == s[ptr3]:
                    currLen = ptr3 - ptr1 + 1
                    if currLen > resLen:
                        resLen = currLen
                        res = s[ptr1:ptr3+1]
                else:
                    break
                ptr1 -= 1
                ptr3 += 1

        return res
