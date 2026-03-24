def clean_text(text):
    if "*** START OF" in text.upper():
        text = text.split("*** START OF", 1)[1]
        text = text[text.index("\n"):].strip()
    if "*** END OF" in text.upper():
        text = text.split("*** END OF", 1)[0]
    return text.strip()
