from collections import deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0

        # Prevent revisiting beginWord if it happens to appear in wordList
        word_set.discard(beginWord)
        word_len = len(beginWord)
        queue = deque([(beginWord, 1)])

        while queue:
            word, length = queue.popleft()

            for i in range(word_len):
                orig = word[i]
                prefix = word[:i]
                suffix = word[i + 1 :]

                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c == orig:
                        continue
                    candidate = prefix + c + suffix

                    if candidate == endWord:
                        return length + 1

                    if candidate in word_set:
                        # Remove on enqueue so each word is queued at most once
                        word_set.remove(candidate)
                        queue.append((candidate, length + 1))

        return 0