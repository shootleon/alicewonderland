# simply cleans the useless texts at the start of the book so it won't mess up my future code when i'll try to display the most reused words
def clean_text(text):
    if "*** START OF" in text.upper():
        text = text.split("*** START OF", 1)[1]
        text = text[text.index("\n"):].strip()
    if "*** END OF" in text.upper():
        text = text.split("*** END OF", 1)[0]
    return text.strip()
