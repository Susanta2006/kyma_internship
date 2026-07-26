import nltk

#DEFAULT_RESOURCES = ["punkt", "punkt_tab", "stopwords", "wordnet", "omw-1.4"]
DEFAULT_RESOURCES = ["punkt", "punkt_tab", "stopwords", "wordnet", "omw-1.4", "averaged_perceptron_tagger"]

def ensure_nltk_resources(*resources):
    """Download the requested NLTK resources if needed."""
    resources_to_download = resources or DEFAULT_RESOURCES

    for resource in resources_to_download:
        print(f"Downloading {resource}...")
        try:
            nltk.download(resource, quiet=True)
        except Exception as exc:
            print(f"Warning: could not download resource '{resource}': {exc}")

    return True


if __name__ == "__main__":
    ensure_nltk_resources(*DEFAULT_RESOURCES)
    print("\n====================================")
    print("NLTK setup completed successfully!")
    print("You do not need to run this file again.")
    print("====================================")
