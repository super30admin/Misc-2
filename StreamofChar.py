class StreamChecker:

    def __init__(self, words: List[str]):
        self.trie = {}
        self.stream = []

        # Store the words in reverse so we can search backward through the stream
        for word in words:
            node = self.trie

            for char in reversed(word):
                if char not in node:
                    node[char] = {}

                node = node[char]

            node["#"] = True

    def query(self, letter: str) -> bool:
        self.stream.append(letter)
        node = self.trie

        # Start from the newest character and move backward
        for char in reversed(self.stream):
            if char not in node:
                return False

            node = node[char]

            # A complete word is found
            if "#" in node:
                return True

        return False


# Explanation:
# I use a Trie to store all the words, but I insert each word in reverse order.
# Every new query character is added to the stream.
# I then check the stream backward because the newest character comes first.
# If I reach the end marker in the Trie, it means one of the words was found.
# If a character does not exist in the Trie, there is no matching word ending at this position.

# Time Complexity: O(L) per query - L is the maximum word length.
# Space Complexity: O(N + S) - N is the total number of characters in all words, and S is the stream size.