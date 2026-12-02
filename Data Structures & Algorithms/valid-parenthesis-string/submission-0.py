class Solution:
    def checkValidString(self, s: str) -> bool:
        open_stack = []
        star_stack = []
        for i, v in enumerate(s):
            if v == "(":
                open_stack.append(i)
            elif v == "*":
                star_stack.append(i)
            else:
                if len(open_stack) > 0:
                    open_stack.pop()
                elif len(star_stack) > 0:
                    star_stack.pop()
                else:
                    return False
        
        if len(open_stack) > len(star_stack):
            return False

        for _ in range(len(open_stack)):
            i = open_stack.pop()
            j = star_stack.pop()
            if i > j:
                return False
        return True
                