class Solution(object):
    def decodeMessage(self, key, message):
        abc = "abcdefghijklmnopqrstuvwxyz"
        unique =""

        for char in key:
            if char != " " and char not in unique:
                unique += char
        
        mapping = {}

        for i in range(26):
            mapping[unique[i]] = abc[i]
        
        decoded = ""

        for char in message:
            if char == " ":
                decoded += " "
            
            else:
                decoded += mapping[char]
        
        return decoded