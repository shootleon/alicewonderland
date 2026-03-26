import spacy

# on charge le petit modèle anglais de spacy
IA = spacy.load("en_core_web_sm")

def get_entities_char(text):
    # on cherche tous les persos dans le texte
    info = IA(text)
    characters = set()
    for ent in info.ents:
        if ent.label_ == "PERSON":
            characters.add(ent.text)
    return sorted(list(characters))

def get_entities_loc(text):
    # pareil mais pour les lieux cette fois
    info = IA(text)
    locations = set()
    for ent in info.ents:
        if ent.label_ in ("GPE", "LOC"):
            locations.add(ent.text)
    return sorted(list(locations))

def get_entities(text):
    # on regroupe tout dans un dict
    return {
        "characters": get_entities_char(text),
        "locations": get_entities_loc(text)
    }