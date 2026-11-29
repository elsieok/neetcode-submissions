class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.end = True

    def search(self, word: str, node=None) -> bool:
        if not node:
            node = self.root
        if len(word) == 0:
            return node.end

        c = word[0]
        remaining = word[1:]
        
        if c == '.':
            for child in node.children.values():
                if self.search(remaining, child):
                    return True

        if c not in node.children:
            return False
        return self.search(remaining, node.children[c])
