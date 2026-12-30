class TrieNode:
    def __init__(self):
        # Stores child nodes
        self.children = {}
        # True if node represents end of word
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        # Root node
        self.root = TrieNode()
-
    # Insert a word
    def insert(self, word):
        node = self.root

        for char in word:

            # Create new node if character not exists
            if char not in node.children:
                node.children[char] = TrieNode()

            # Move to child node
            node = node.children[char]

        # Mark end of word
        node.is_end_of_word = True

    # Search complete word
    def search(self, word):
        node = self.root

        for char in word:

            if char not in node.children:
                return False

            node = node.children[char]

        return node.is_end_of_word

    # Check prefix
    def starts_with(self, prefix):
        node = self.root

        for char in prefix:

            if char not in node.children:
                return False

            node = node.children[char]

        return True




trie = Trie()

# Insert words
trie.insert("cat")
trie.insert("car")
trie.insert("care")
trie.insert("dog")

# Search words
print(trie.search("cat"))     # True
print(trie.search("car"))     # True
print(trie.search("care"))    # True
print(trie.search("can"))     # False

# Prefix checking
print(trie.starts_with("ca"))  # True
print(trie.starts_with("do"))  # True
print(trie.starts_with("xy"))  # False