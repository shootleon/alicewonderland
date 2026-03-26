from modules.fetch import download_book, infos
from modules.lexdiv import lexdiv
from modules.entities import get_entities
from modules.summarize import summy
from modules.similar import get_similar
from modules.topics import get_topics

def get_card(book_id):
    # on télécharge le texte une seule fois et on s'en sert pour tout
    text = download_book(book_id)
    return {
        "info": infos(book_id),
        "lexdiv": lexdiv(text),
        "topics": get_topics(text),
        "entities": get_entities(text),
        "summary": summy(text),
        "similar": get_similar(book_id)
    }