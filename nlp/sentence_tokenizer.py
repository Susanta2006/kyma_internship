from set_up_nltk import ensure_nltk_resources

ensure_nltk_resources("punkt", "punkt_tab")

from nltk.tokenize import sent_tokenize

paragraph = """
Artificial Intelligence is transforming industries.
It helps automate repetitive tasks.
NLP is one branch of AI.
"""

tokens = sent_tokenize(paragraph)

print("Original Document:")
print(paragraph)

print("\nTokenized:")
print(tokens)