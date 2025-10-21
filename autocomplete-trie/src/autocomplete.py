from src.trie import Trie
from src.corpus_loader import load_corpus_file

class Autocomplete:
    def __init__(self, corpus_path=None, memory_path=None):
        self.trie = Trie()
        self.memory_path = memory_path
        if corpus_path:
            for word, freq in load_corpus_file(corpus_path):
                self.trie.insert(word.lower(), freq)
        if memory_path:
            for word, freq in load_corpus_file(memory_path):
                self.trie.insert(word.lower(), freq)

    def suggest(self, prefix, k=5):
        suggestions = self.trie.suggest(prefix.lower())
        return sorted(suggestions, key=lambda x: x[1], reverse=True)[:k]

    def learn(self, word, weight=5):
        self.trie.insert(word.lower(), weight)
        if self.memory_path:
            with open(self.memory_path, "a", encoding="utf-8") as f:
                f.write(f"{word.lower()},{weight}\n")