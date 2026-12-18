def clean_names(text):
    text = text.strip()
    if not text:
        return ""
    names = text.split()
    names = [name.title() for name in names]
    return ", ".join(names)
def main():
    tests = [
        "   аННА   иВАН    МАРИЯ  ",
        "  пЕТР  ",
        "     ",
    ]
    for t in tests:
        print(repr(t), "->", repr(clean_names(t)))
if __name__ == "__main__":
    main()