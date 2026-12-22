#387-First unique character in string -
#Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.

 

class Solution(object):
    def firstUniqChar(self, s):

        count={}
        for ch in s:
            count[ch]=count.get(ch,0)+1
        for i in range(len(s)):
            if count[s[i]]==1:
                return i

        return -1
