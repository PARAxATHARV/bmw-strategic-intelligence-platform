import re
from bs4 import BeautifulSoup


def clean_html(text: str) -> str:
    if not text:
        return ""

    soup = BeautifulSoup(text, "html.parser")
    return soup.get_text(separator=" ")


def normalize_whitespace(text: str) -> str:
    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)
    return text.strip()


def remove_urls(text: str) -> str:
    if not text:
        return ""

    return re.sub(r"http\S+|www\S+", "", text)


def clean_text(text: str) -> str:
    text = clean_html(text)
    text = remove_urls(text)
    text = normalize_whitespace(text)
    return text


if __name__ == "__main__":
    sample = "<p>BMW expands EV production.</p>   https://example.com"
    print(clean_text(sample))