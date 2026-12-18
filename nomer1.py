def clean_names(text):
    text = text.strip()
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
main()