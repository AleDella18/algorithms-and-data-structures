def mergeTriplets(triplets,target):
    find = [False]*3

    for a,b,c in triplets:
        if not find[0] and a==target[0] and b<=target[1] and c<=target[2]:
            find[0] = True
        
        if not find[1] and a <= target[0] and b==target[1] and c<=target[2]:
            find[1] = True

        if not find[2] and a <= target[0] and b <= target[1] and c==target[2]:
            find[2] = True
        
        if find[0] and find[1] and find[2]:
            print("True")
            return
    
    print("False")
    return


# test 1
mergeTriplets([[1,2,3],[7,1,1]],[7,2,3])

# test 2
mergeTriplets([[2,5,6],[1,4,4],[5,7,5]],[5,4,6])