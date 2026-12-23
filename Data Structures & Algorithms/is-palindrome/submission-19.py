''' to solve the problem of valid palindrome, we can use the approach of reversing the string, as per the question, we would only need to consider the alphanumeric values and ignore the non alphanumeric values, we can convert all the alphanumeric values to lower case for consistency, later we can check whether the empty string "newStr" is equal to that of it's reverse, if yes, return true, else False...

the time complexity for it is O(n)
the space complexity for it is O(n)'''


# class Solution:
#     def is Palindrome(self, s: str) -> bool:
#         newStr = ''
#         for c in s:
#             if c.isalnum():
#                 newStr += c.lower()
#         return newStr == newStr[::-1]

''''''

# class Solution:
#     def isPalindrome(self, s:str) -> bool:
#         l, r = 0, len(s) - 1

#         while l < r:
#             while l < r and not self.alphaNum(s[l]):
#                 l += 1
#             while r > l and not self.alphaNum(s[r]):
#                 r -= 1
#             if s[l].lower() != s[r].lower():
#                 return False
#             l,r = l+1, r-1
#         return True

#     def alphaNum(self, c):
#         return (ord('A') <= ord(c) <= ord('Z') or
#                 ord('a') <= ord(c) <= ord('z') or
#                 ord('0') <= ord(c) <= ord('9'))




class Solution:
    def isPalindrome(self, s:str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not self.alphaNum(s[l]):
                l += 1
            while r > l and not self.alphaNum(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l,r = l+1, r-1
        return True
    
    def alphaNum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))