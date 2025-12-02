from collections import deque

class WordDictionaryNode:
    def __init__(self):
        self.children = {}
        self.end = False
    
class WordDictionary:
    def __init__(self):
        self.root = WordDictionaryNode()

    def addWord(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = WordDictionaryNode()
            curr = curr.children[c]
        curr.end = True
    
    def search(self,word):
        curr = self.root
        l = len(word)
        i = 0
        q = deque()
        q.append((i,curr))
        
        while q:
            tuple = q.popleft()
            i = tuple[0]
            curr = tuple[1]
            if curr.end and i==l:
                return True
            if i<l:
                c = word[i]
                if c=='.':
                    for key in curr.children:
                        q.append((i+1,curr.children[key]))
                elif c in curr.children:
                    q.append((i+1,curr.children[c]))
        
        return False


    

# test1
wordDictionary = WordDictionary()
wordDictionary.addWord("day")
wordDictionary.addWord("bay")
wordDictionary.addWord("may")
wordDictionary.search("say")        #return false
wordDictionary.search("day")        #return true
wordDictionary.search(".ay")        #return true
wordDictionary.search("b..")        #return true
