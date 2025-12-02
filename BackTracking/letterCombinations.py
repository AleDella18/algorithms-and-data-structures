def letterCombinations(digits):
    dict = {2:"abc",
            3:"def",
            4:"ghi",
            5:"jkl",
            6:"mno",
            7:"pqrs",
            8:"tuv",
            9:"wxyz",
            }
    res = []
    
    for i in range(len(digits)):
        l = len(res)
        if not l:
            l+=1
        num = int(digits[i])
        for j in range(l):
            if l!=1:
                combination = res[0]
                res.pop(0)
            for z in range(len(dict[num])):
                if l==1:
                    res.append(dict[num][z])
                else:
                    res.append(combination+dict[num][z])
    
    print(res)
    return


# test 1
letterCombinations("34")

# test 2
letterCombinations("")
