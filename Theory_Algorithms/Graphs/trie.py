class TreeNode:
    def __init__(self):
        self.children = {}
        self.end = False


class Trie:
    def __init__(self):
        self.root = TreeNode()
    

    def insert(self,word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c]=TreeNode()
            curr = curr.children[c]

        curr.end = True
    

    def search(self,word):
        curr = self.root
        for c in word:
            if c not in curr:
                return False
            curr=curr.children[c]
        return curr.end
    
    
    def startsWith(self,word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                return False
            curr=curr.children[c]
        return True
    




