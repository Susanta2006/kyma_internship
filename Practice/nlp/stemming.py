from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

words = ["running", "jumps", "easily", "fairly"]

print("Original words --> Stemmed words")
#stemmed_words = [stemmer.stem(word) for word in words]
for word in words:
    stemmed_word = stemmer.stem(word)
    
    print(f"{word} --> {stemmed_word}")
