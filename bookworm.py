import argparse
from modules.entities import get_entities
from modules.summarize import summy
from modules.similar import get_similar
from modules.card import get_card
from modules.fetch import download_book
from modules.lexdiv import lexdiv
def main():
    parser = argparse.ArgumentParser(description="bookworm - NLP engine for Project Gutenberg books")
    parser.add_argument("--lexdiv", type=int, metavar="ID")
    parser.add_argument("--topics", type=int, metavar="ID")
    parser.add_argument("--entities", type=int, metavar="ID")
    parser.add_argument("--summarize", type=int, metavar="ID")
    parser.add_argument("--similar", type=int, metavar="ID")
    parser.add_argument("--card", type=int, metavar="ID")

    args = parser.parse_args()

    if args.lexdiv:
        text = download_book(args.lexdiv)
        print(lexdiv(text))
    elif args.topics:
        print("topics pas encore disponible")
    elif args.entities:
        text = download_book(args.entities)
        print(get_entities(text))
    elif args.summarize:
        text = download_book(args.summarize)
        print(summy(text))
    elif args.similar:
        print(get_similar(args.similar))
    elif args.card:
        print(get_card(args.card))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()