from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from modules.fetch import download_book

# les 21 livres sur lesquels on travaille
book_list = {
    11: "Alice's Adventures in Wonderland",
    12: "Through the Looking-Glass",
    16: "Peter Pan",
    55: "The Wonderful Wizard of Oz",
    113: "The Secret Garden",
    120: "Treasure Island",
    236: "The Jungle Book",
    108: "The Return of Sherlock Holmes",
    834: "The Memoirs of Sherlock Holmes",
    863: "The Mysterious Affair at Styles",
    1661: "The Adventures of Sherlock Holmes",
    61262: "Poirot Investigates",
    69087: "The Murder of Roger Ackroyd",
    70114: "The Big Four",
    35: "The Time Machine",
    36: "The War of the Worlds",
    84: "Frankenstein",
    159: "The Island of Doctor Moreau",
    164: "Twenty Thousand Leagues under the Sea",
    345: "Dracula",
    68283: "The Call of Cthulhu"
}

def load_books():
    # on télécharge tous les livres et on garde leurs ids
    all_texts = []
    all_ids = []
    for bid in book_list:
        txt = download_book(bid)
        all_texts.append(txt)
        all_ids.append(bid)
    return all_ids, all_texts

def vecto(all_texts):
    # on transforme chaque livre en vecteur de mots
    v = TfidfVectorizer(stop_words="english")
    return v.fit_transform(all_texts)

def scores(matrix, idx):
    # on compare un livre avec tous les autres
    return cosine_similarity(matrix[idx], matrix).flatten()

def get_similar(book_id):
    # on retourne les 5 titres les plus proches triés par score
    all_ids, all_texts = load_books()
    matrix = vecto(all_texts)
    idx = all_ids.index(book_id)
    similar = []
    for i, s in enumerate(scores(matrix, idx)):
        if all_ids[i] != book_id:
            similar.append((book_list[all_ids[i]], s))
    similar.sort(key=lambda x: x[1], reverse=True)
    return [title for title, s in similar[:5]]