from modules.fetch import download_book
from modules.clean import clean_text

# creates and clean the books with the help of fetch.py and clean.py
def load_book(book_id):
    uncleaned_book = download_book(book_id)
    return clean_text(uncleaned_book)

# make sure it'll only download all of the books when i execute this file so it doesn't download them whenever i try to import this file
if __name__ == "__main__":
    BOOK_IDS = [11, 12, 16, 55, 113, 120, 236, 108, 834, 863, 1661, 61262, 69087, 70114, 35, 36, 84, 159, 164, 345]
    for book_id in BOOK_IDS:
        print(f"Downloading {book_id}...")
        load_book(book_id)
