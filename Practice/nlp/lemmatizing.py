from set_up_nltk import ensure_nltk_resources
ensure_nltk_resources("wordnet", "omw-1.4", "averaged_perceptron_tagger")
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
lemmatizer = WordNetLemmatizer()

# we need to use wordnet's POS tags for better lemmatization,
# so we will map the POS tags from nltk's pos_tag to wordnet's POS tags.

def get_wordnet_pos(treebank_tag):
    """
    Helper function to map NLTK's Treebank tags to WordNet's POS tags.
    it will automatically map words to their correct part of speech for better lemmatization.
    """
    if treebank_tag.startswith('J'):
        return wordnet.ADJ    # Adjective ('a')
    elif treebank_tag.startswith('V'):
        return wordnet.VERB   # Verb ('v')
    elif treebank_tag.startswith('N'):
        return wordnet.NOUN   # Noun ('n')
    elif treebank_tag.startswith('R'):
        return wordnet.ADV    # Adverb ('r')
    else:
        # As a default fallback, WordNetLemmatizer defaults to Noun anyway.
        return wordnet.NOUN 

words = [
    "running",
    "studies",
    "raining",
    "cars",
    "children",
    "quickly",
    "heavily",  
    "happiest",
    "better"
]

# pos_tag will help us identify the part of speech of each word, which is important for accurate lemmatization.

tagged_words = nltk.pos_tag(words)

print("Original words --> Lemmatized words")
for word, tag in tagged_words:
    wnt = get_wordnet_pos(tag)
    lemmatized_word = lemmatizer.lemmatize(word, pos=wnt)
    #if word.endswith('ing'):
    #    lemmatized_word = lemmatizer.lemmatize(word, pos='v')  
    #else:
    #    lemmatized_word = lemmatizer.lemmatize(word, pos='n') 
    print(f"{word} --> {lemmatized_word}")
    