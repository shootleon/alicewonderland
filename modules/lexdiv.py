def lexdiv(text):
    words = text.lower().split()

    tok = len(words)        # total number of words

    typ = len(set(words))   # number of different words

    hap = 0
    for w in set(words):    # count words that appear only once
        if words.count(w) == 1:
            hap += 1

    ttr = typ / tok         # ratio of different words to total words

    total_chars = 0
    for w in words:         # sum of all characters in all words
        total_chars += len(w)
    mwl = total_chars / tok # average number of characters per word

    mwf = tok / typ         # average number of times each word appears

    return {"tok": tok, "typ": typ, "hap": hap, "ttr": ttr, "mwl": mwl, "mwf": mwf}
