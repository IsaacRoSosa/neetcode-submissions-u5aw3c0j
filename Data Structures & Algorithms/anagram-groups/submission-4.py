class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            alphabet = [0] * 27
            for letter in word:
                alphabet[ ord(letter) - ord("a")] += 1
            if tuple(alphabet) in anagrams:
                anagrams[tuple(alphabet)].append(word)
            else:
                anagrams[tuple(alphabet)] = [word]
        ans = []
        for group in anagrams.values(): ans.append(group)
        return ans


        