def carFleet(target,position,speed):
   # create a list of corrisponing pair and positions
   pair = [[p,s] for p,s in zip(position,speed)]
   # initialize a stack
   stack = []
   for p,s in sorted(pair)[::-1]:
      # compute the time the current car needs to arrive to target
      t = (target-p)/s
      # push this time to the stack
      stack.append(t)
      # check if there are enought element in the stack for compare
      if (len(stack)>= 2):
         # do compare
         if (stack[-1]<=stack[-2]):
            stack.pop()
   print(len(stack))
   return



# test1
carFleet(10,[1.4],[3,2])

# test2
carFleet(10,[4,1,0,7],[2,2,1,1])

# test3
carFleet(12,[10,8,0,5,3],[2,4,1,1,3])

# test4
carFleet(100,[0,2,4],[4,2,1])

# test 5
carFleet(10,[0,4,2],[2,1,3])