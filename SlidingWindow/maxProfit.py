def maxProfit(prices):
    profit = 0
    min = prices[0]
    
    for i in range(1,len(prices)):
        if prices[i]>min:
            if profit<prices[i]-min:
                profit=prices[i]-min
        else:
            min = prices[i]
    
    print(profit)
    return


# test1
maxProfit([10,1,5,6,7,1])

# test2
maxProfit([10,8,7,5,2])