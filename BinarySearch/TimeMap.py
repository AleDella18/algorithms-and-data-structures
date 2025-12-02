class TimeMap:

    def __init__(self):
        # is a dictionary
        self.dict = {}
    
    def set(self, key, value, timestamp):
        # checks if key is not in the dictionary
        if key not in self.dict:
            # adding a new key-value pair
            self.dict[key] = []
        # add the new value, timestamp list to the value of the key
        self.dict[key].append((value, timestamp))
    
    def get(self, key, timestamp):
        res = ""
        if key not in self.dict:
            return ""
        end = len(self.dict[key])-1
        begin = 0
        array = self.dict[key]
        while begin<=end:
            m = (begin+end)//2
            if (array[m][1]<=timestamp):
                res = array[m][0]
                begin = m+1
            else:
                end = m-1
        return res