class Solution:
    def isPalindrome(self, s: str) -> bool:
        text_cleaned = "".join(char.lower() for char in s if char.isalnum())
        return text_cleaned == text_cleaned[::-1]

        