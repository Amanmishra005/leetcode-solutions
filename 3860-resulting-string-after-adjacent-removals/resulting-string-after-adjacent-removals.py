class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for i in s:
            if stack:
                diff = abs(ord(stack[-1]) - ord(i))

                if diff == 1 or diff == 25:
                    stack.pop()
                    continue

            stack.append(i)

        return "".join(stack)