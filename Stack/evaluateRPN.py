def evaluateRPN(tokens):
    l = len(tokens)
    stack = []
    res = 0
    for i in range(l):
        # check if it is an operand
        if ((tokens[i]=="+") or (tokens[i]=="-") or (tokens[i]=="*") or (tokens[i]=="/")):
            # since now we are dealing with an operator, extract its arguments
            arg2 = stack.pop()
            arg1 = stack.pop()
            if (tokens[i]=="+"):
                res = arg1+arg2
            elif (tokens[i]=="-"):
                res = arg1-arg2
            elif (tokens[i]=="*"):
                res = arg1*arg2
            else:
                res = int(float(arg1)/ arg2)
            # push the result of the expression into the stack
            stack.append(res)
        else:
            stack.append(int(tokens[i]))
    return stack[0]


# test 1
evaluateRPN(["1","2","+","3","*","4","-"])

# test 2
evaluateRPN(["10","6","9","3","+","-11","*","/","*","17","+","5","+"])