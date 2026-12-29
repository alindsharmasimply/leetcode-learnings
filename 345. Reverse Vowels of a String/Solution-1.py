class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = []
        result_str = ""
        for char in s:
            if char in ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]:
                vowels.append(char)
        count = 0
        for char in s:
            if char in ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]:
                result_str += vowels[len(vowels) - 1 - count]
                count += 1
            else:
                result_str += char
        return result_str
