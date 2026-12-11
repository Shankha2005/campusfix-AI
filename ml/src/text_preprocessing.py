import re
import string


DEFAULT_STOPWORDS = {
    "a",
    "an",
    "the",
    "is",
    "are",
    "am",
    "was",
    "were",
    "in",
    "on",
    "at",
    "to",
    "for",
    "from",
    "of",
    "and",
    "or",
    "with",
    "my",
    "our",
    "this",
    "that",
    "there",
    "near",
    "has",
    "have",
    "had",
    "not",
    "working",
}


def clean_text(text: str) -> str:
    """
    Basic text cleaning for complaint/lost-found matching.
    """

    if not text:
        return ""

    text = text.lower()
    text = text.replace("/", " ")
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()

    return text


def remove_stopwords(text: str, stopwords: set[str] | None = None) -> str:
    stopwords = stopwords or DEFAULT_STOPWORDS
    words = clean_text(text).split()

    filtered_words = [word for word in words if word not in stopwords]

    return " ".join(filtered_words)


def normalize_text(text: str) -> str:
    """
    Clean text and remove common stopwords.
    """

    return remove_stopwords(text)