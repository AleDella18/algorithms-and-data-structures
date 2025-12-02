class LRUCache:

    def __init__(self,capacity):
        self.capacity = capacity
        self.length = 0
        self.dict = {}
        self.lru = {}
    

    def get(self,key):
        if key not in self.dict:
            return -1
        # checks if key is in lru
        if key in self.lru:
            del self.lru[key]
        self.lru[key] = key
        return self.dict[key]
    
    def put(self,key,value):
        # check if update lenght
        if key not in self.dict:
            self.length+=1
        self.dict[key]=value
        # check if remove some elements
        if (self.length>self.capacity):
            oldkey = next(iter(self.lru))
            # remove the least recent used key
            del self.dict[oldkey]
            self.length-=1
            # delete it from lru
            del self.lru[oldkey]
        if key in self.lru:
            del self.lru[key]
        self.lru[key] = key
    

# Test 1
lRUCache = LRUCache(2)
lRUCache.put(1, 10)   # cache: {1=10}
print(lRUCache.get(1))       # return 10
lRUCache.put(1, 20)   # cache: {1=10, 2=20}
lRUCache.put(3, 30)   # cache: {2=20, 3=30}, key=1 was evicted
print(lRUCache.get(2))       # returns 20
print(lRUCache.get(1))       # return -1 (not found)