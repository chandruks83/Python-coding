from collections import defaultdict

def group_anagram(words):
    anagram_words = defaultdict(list)  #create an empty dictionary with list values as default type
    for word in words:
        key = ''.join(sorted(word)) #get each of the words in sorted order
        anagram_words[key].append(word) #anagrams will be grouped based on a single key (e.g., eat, tea, ate will be grouped in 'eat' key)

    return list(anagram_words.values()) #return only the dictionary values as a list of list

print(group_anagram(["eat", "tea", "tan", "ate", "nat", "bat"]))
        
