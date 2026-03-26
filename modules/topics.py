import re
from collections import Counter

# Words to ignore when finding important words
STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "up", "about", "is", "are", "was", "were",
    "this", "that", "i", "you", "he", "she", "it", "we", "they", "me", "my",
    "her", "had", "all", "out", "down", "not", "his", "had", "one", "when", "what",
    "their", "have", "don't", "how", "don't", "it's", "i'm", "there", "them", "could",
    "get", "it,", "it", "its"
}

def get_top_words(text, n=10):
    # Returns the n most frequent meaningful words from a text
    words = text.lower().split()
    good_words = []
    for word in words:
        if word not in STOPWORDS and len(word) > 2:
            good_words.append(word)
    count = Counter(good_words)
    top = []
    for word, _ in count.most_common(n):
        top.append(word)
    return top

def get_topics(text):
    # Splits the book into 4 equal sections and returns the top 10 words of each
    all_words = text.split()
    size = len(all_words) // 4
    topics = {}
    for i in range(4):
        start = i * size
        end = (i + 1) * size
        chunk = " ".join(all_words[start:end])
        topics[i + 1] = get_top_words(chunk)
    return topics

if __name__ == "__main__":
    from modules.load import load_book
    text = load_book(11)
    print(get_topics(text))
