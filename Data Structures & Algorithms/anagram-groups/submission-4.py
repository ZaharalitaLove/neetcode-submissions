from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # PLAN #
            #dictionary of unique letter groups
                #ex. dict = {[s,t,o,p]:["tops", "stop","pots"],[h,a,t]:["hat"]}

            #check each string to see if it contains all the letters in a group by
            #removing letters that match until string is empty (anagram) or not (not anagram)
            #check if they are the same length before checking to avoid unnecessary checks
            #create unique dict by checking if group of letters already exists
        # OUTLINE #
            #itterate strs, adding the letters in a string to the dict based on conditional
                #for each entry in the dictionary check if length of list = length of string
                    #if yes, check if each character in the key can be found in the string removing every
                    #    found character and stopping if one isnt found

                    # if all characters are found (string is empty after check) add it to the list under the matching key
                #if none of the keys are the same length of the string/none match, add the strings characters to a
                #    list and make it a new key in dict
            #return the items in the dict in a list

        # if len(strs) < 1:
        #     return []
        # groups = {strs[0]: [strs[0]]}

        # for s in strs[1:]:
        #     anagram = False
        #     for g in groups.keys():
        #         if len(s) != len(g):
        #             continue

        #         s_copy = s
        #         for char in g:
        #             if char not in s_copy:
        #                 break
        #             s_copy = s_copy.replace(char,"",1)
        #         if s_copy == "":
        #             groups[g].append(s)
        #             anagram =True
        #             break
        #     if not anagram:
        #          groups[s] = [s]

        groups = defaultdict(list)
        for s in strs:
            sorted_s = "".join(sorted(s))
            
            groups[sorted_s].append(s)
            
           
        return list(groups.values())

