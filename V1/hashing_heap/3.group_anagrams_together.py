# Given an array of strings, return all groups of strings that are 

def groupAnagrams(words, result):

    sort_list = ["".join(sorted(word)) for word in words] # ['act', 'dgo', 'act', 'dgo', 'act']

    hash_map = {}

    for i,e in enumerate(sort_list):
        hash_map.setdefault(e, []).append(i) # {'act': [0, 2, 4], 'dgo': [1, 3]}

    for indeces in hash_map.values():
        result.append([words[index] for index in indeces])


if __name__ == "__main__":
    words = ["cat", "dog", "tac", "god", "act"]
    result = []
    groupAnagrams(words, result)
    print(result)










# Anagrams
# FIRED and FRIED -> DEFIR(sorted) are anagrams
# LISTEN and SILENT -> EILNST(sorted) are anagrams
