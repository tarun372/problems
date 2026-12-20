from collections import defaultdict, deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0

        word_len = len(beginWord)
        # Map each 1-character wildcard pattern (e.g., "h*t") to matching words
        buckets = defaultdict(list)
        for word in word_set:
            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1 :]
                buckets[pattern].append(word)

        visited = {beginWord}
        queue = deque([(beginWord, 1)])

        while queue:
            word, length = queue.popleft()

            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1 :]
                # Pop removes the bucket immediately to avoid rescanning the same clique
                for neighbor in buckets.pop(pattern, ()):
                    if neighbor == endWord:
                        return length + 1
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, length + 1))

        return 0