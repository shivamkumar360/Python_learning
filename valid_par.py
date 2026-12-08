def valid_par(str):
    stack=[]
    matching = {
    ')': '(',
    ']': '[',
    '}': '{'}
    for  ch in str:
        if ch in "({[":
            stack.append(ch)
        else:
            if not stack or stack[-1]!=matching[ch]:
                return False
            stack.pop()

    return len(stack)==0


print(valid_par("()"))
print(valid_par("()[]{}"))
print(valid_par("(]"))
print(valid_par("([)]"))
print(valid_par("{[]}"))
print(valid_par("((("))


