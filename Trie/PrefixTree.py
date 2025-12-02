class PrefixTreeNode:

    def __init__(self):
        self.children = {}
        self.end = False
    
class PrefixTree:

    def __init__(self):
        self.root = PrefixTreeNode()
    
    def insert(self,word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                # add to the current PrefixTreeNode the key-value pair
                curr.children[c] = PrefixTreeNode()
            # move to the hashmap (PrefixTreeNode) for the next char
            curr = curr.children[c]
        curr.end = True
    
    def search(self,word):
        curr=self.root
        for c in word:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return curr.end
    
    def startsWith(self, prefix):
        curr = self.root
        for c in prefix:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return True


# test 1
prefixTree = PrefixTree()
prefixTree.insert("dog")
prefixTree.search("dog")     #return true
prefixTree.search("do")      #return false
prefixTree.startsWith("do")  #return true
prefixTree.insert("do")
prefixTree.search("do")      #return true 