class Solution:
    def isValid(self, s: str) -> bool:
        checked_list = {"(": ")", "{" : "}", "[": "]"}
        stack = []
        for char in s:
            if char in checked_list:
                stack.append(char)
            else:
                if not stack or checked_list[stack.pop()] != char:
                    return False
        return len(stack) == 0