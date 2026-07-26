from set_up_nltk import ensure_nltk_resources
ensure_nltk_resources("punkt","punkt_tab","stopwords")

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

sentence = "Artificial Intelligence is changing the world, python is a programming language, and AI is a branch of computer science."

words = word_tokenize(sentence)
stop_words = stopwords.words("english")

filtered_words = []

for word in words:
    if word.lower() not in stop_words:
        filtered_words.append(word)
        
print("Original sentence:")
print(sentence)

print("\nFiltered words (stop words removed):")
print(filtered_words)