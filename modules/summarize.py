from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

def prepare(text):
    # on prépare le texte pour que sumy puisse le lire
    return PlaintextParser.from_string(text, Tokenizer("english"))

def choose_sentences(parser, nb=5):
    # LSA choisit les phrases les plus importantes
    important_phrase = LsaSummarizer()
    return important_phrase(parser.document, sentences_count=nb)

def summy(text):
    # on colle les phrases ensemble et c'est le résumé
    parser = prepare(text)
    sentences = choose_sentences(parser)
    result = ""
    for i in sentences:
        result += str(i) + " "
    return result.strip()