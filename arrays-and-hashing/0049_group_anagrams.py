# Time/space: O(n*(m+1)) average, fixed alphabet | Space: O(n) including group keys and output references
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # Group words by a canonical character-frequency signature.
        main = {}
        for i in range(len(strs)):
            current_word = strs[i]
            ana = {}
            for letter in range(len(current_word)):
                current_letter = current_word[letter]
                if current_letter in ana:
                    ana[current_letter] +=1
                else:
                    ana[current_letter] = 1
            # Sort the frequency pairs and convert to a hashable tuple.
            sorted_key = tuple(sorted(ana.items()))
            if sorted_key in main:
                main[sorted_key].append(current_word)
            else:
                word_list = [current_word]
                main[sorted_key] = word_list
        return list(main.values())
