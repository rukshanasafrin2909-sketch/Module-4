# function to check whether 
# first and last character of words match
def match_words(words):
	count = 0
	list = []
	for word in words:
		if len(word) > 1 and word[0] == word[-1]:
			ctr += 1
			list.append(word)
	
	print("List of words with first and last character same\n", list)
	return count
	
count = match_words(['abc', 'cff','xyz', 'aba', '1221'])
print("Number of words having first and last character same:", count)