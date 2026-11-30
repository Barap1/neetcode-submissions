class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        pairs = {
            "}":"{",
            ")":"(",
            "]":"["
        }

        for c in s:
            if c in pairs: #its closing
                # if pair at top of stack
                if stack and pairs[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else: # opening
                #add to stack
                stack.append(c)
        return not stack