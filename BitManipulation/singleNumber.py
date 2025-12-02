def singleNumber(nums):
    res = 0
    for n in nums:
        # because every n^n = 0 (hence the duplicates cancels out) and n^0 = n (hence the single one is preserved)
        res = res^n
    print(res)


# test 1
singleNumber([3,2,3])

# test 2
singleNumber([7,6,6,7,8])