from collections import defaultdict

class Solution:
    # idea behind working, a function to check anagrams
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_dict = defaultdict(list)
        
        for s in strs:
            count = [0] * 26
            for c in s:
                # ord gives the ascii value of the character
                count[ord(c) - ord('a')] += 1
            
            # make it immutable
            key = tuple(count)
            anagrams_dict[key].append(s)
        
        return list(anagrams_dict.values())