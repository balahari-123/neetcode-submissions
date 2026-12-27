class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid = {"}":"{", "]":"[", ")": "("}
        for a in s:
            if a in valid:
                if stack and stack[-1] == valid[a]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(a)
        return True if not stack else False
