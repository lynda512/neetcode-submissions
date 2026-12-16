class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram_groups = {}
        for i in range(len(strs)):
            counts = [0] * 26
            word=strs[i]
            for j in range(len(word)):
                counts[ord(word[j]) - ord('a')]+=1
            key = tuple(counts)
            if key not in anagram_groups:
                anagram_groups[key] = []
            anagram_groups[key].append(word)
        return list(anagram_groups.values())
        
        