def parse_item(line):
    code, sep1, rest = line.partition("|")
    if not sep1:          
        return None
    name, sep2, quantity = rest.partition("|")
    if not sep2:          
        return None
    code = code.strip()
    name = name.strip()
    quantity = quantity.strip()
    if not code or not name or not quantity:
        return None
    if not quantity.isdigit():
        return None
    if int(quantity) <= 0:
        return None
    return (code.upper(), name, int(quantity))
def main():
    tests = [
        "  bk -12 | Тетрадь | 4 ",
        "  pen -1|Ручка|0",
        "a-3|Ластик|два",
        "x-2|Папка",
    ]
    for t in tests:
        print(repr(t), "->", parse_item(t))
if __name__ == "__main__":
    main()