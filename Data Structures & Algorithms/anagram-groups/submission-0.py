class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a_map={}
        for word in strs:
            key = tuple(sorted(word))
            if key in a_map:
                a_map[key].append(word)
            else:
                a_map[key] = [word]

        return list(a_map.values())