def select_orders(codes):
    check = lambda s: s.startswith("ORD-") and len(s) == 8 and s[4:].isdigit()
    return [c.strip().upper() for c in filter(lambda c: check(c.strip().upper()), codes)]
def main():
    tests = [[" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"], []]
    for t in tests:
        print(t, "->", select_orders(t))
if __name__ == "__main__":
    main()