def isValidParenthesis(s):
    l = len(s)
    stack = []
    for i in range(l):
        slen = len(stack)
        # checks if append
        if (s[i]=='(' or s[i]=='[' or s[i]=='{'):
            stack.append(s[i])
        # checks if pop
        elif (slen != 0 and
            ((s[i]==')' and stack[slen-1]=='(') or
            (s[i]==']' and stack[slen-1]=='[') or
            (s[i]=='}' and stack[slen-1]=='{'))):
            stack.pop()
        # checks if invalid
        else:
            return False
    if (len(stack)!= 0):
        return False
    return True


# test1
isValidParenthesis("([{}])")

# test2
isValidParenthesis("[(])")

# test 3
isValidParenthesis("]")