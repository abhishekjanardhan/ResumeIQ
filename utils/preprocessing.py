import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
nltk.download("wordnet")

def preprocess_text(text):

    text = text.lower()

    tokens = word_tokenize(text)

    stop_words = set(stopwords.words("english"))

    tokens = [
        word for word in tokens
        if word.isalnum()
        and word not in stop_words
    ]

    lemmatizer = WordNetLemmatizer()

    tokens = [
        lemmatizer.lemmatize(word)
        for word in tokens
    ]

    return " ".join(tokens)