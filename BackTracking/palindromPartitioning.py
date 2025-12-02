from collections import deque

def isPalindrom(s,begin, end):
    while begin<end:
        if s[begin]==s[end]:
            begin+=1
            end-=1
        else:
            return False
    return True


# for index 0 find all possible palindroms starting from it, append te result to the queue
# for index 1 find all palindroms startig from it, append the result to the queue
# if a partition reaches the end, this means that is a valid partition, containig only palindroms

def partition(s):
    res = []
    
    q = deque()
    # pair current valid partition, index where to try all possibilities
    q.append(([s[0]], 0))
    while q:

        curr = q.popleft()

        partiton = curr[0]
        begin = curr[1]
        if begin==len(s):
            res.append(partiton)
        else:
            # find all possible palindrom from this index
            for end in range(begin, len(s)):
                if isPalindrom(s,begin,end):
                    if begin:
                        q.append((partiton +[s[begin:end+1]],end+1))
                    else:
                        q.append(([s[begin:end+1]], end+1))
    print(res)
    return


# test 1
partition("aab")

# test 2
partition("a")

    