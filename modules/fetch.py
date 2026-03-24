import requests
import os
from modules.clean import clean_text

def download_book(book_id):
    book_path = f"books/{book_id}.txt"
    if os.path.exists(book_path):
        with open(book_path) as i:
            return i.read()
    os.makedirs("books", exist_ok=True)
    text = requests.get(f"https://www.gutenberg.org/ebooks/{book_id}.txt.utf-8").text
    cleaned = clean_text(text)
    open(book_path, "w").write(cleaned)
    return cleaned
