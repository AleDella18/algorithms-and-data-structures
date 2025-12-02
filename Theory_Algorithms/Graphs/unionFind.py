class UnionFind:
    def __init__(self,n):
        self.parent = {n:n for n in range(n)}
        self.rank = {n:1 for n in range(n)}
        self.components = n
    
    def find(self,x):
        p = self.parent[x]
        while p != self.parent[p]:
            self.parent[p] = self.parent[self.parent[p]]
            p = self.parent[p]
        return p
    
    def union(self,x,y):
        p1,p2 = self.find(x),self.find(y)
        if p1==p2:
            print("False")
            return
        
        self.components-=1
        if self.rank[p1]>self.rank[p2]:
            self.parent[p2]=p1
        
        elif self.rank[p2]>self.rank[p1]:
            self.parent[p1]=p2
        
        else:
            self.parent[p2]=p1
            self.rank[p1]+=1
        
        print("True")
        return
    
    def isSameComponent(self,x,y):
        p1,p2 = self.find(x),self.find(y)
        if p1==p2:
            print("True")
            return 
        print("False")
        return
    
    def getNumComponents(self):
        print(str(self.components))
        return
    



# test 1
unionFind=UnionFind(10)
unionFind.isSameComponent(1,3)
unionFind.union(1,2)
unionFind.union(2,3)
unionFind.getNumComponents()
unionFind.isSameComponent(1,3)