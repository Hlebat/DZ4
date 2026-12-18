def make_rating(students):
    return sorted(students, key=lambda s: (-s[1], s[0].lower()))
def main():
    students = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    rating = make_rating(students)
    print("Рейтинг:", rating)
    print("Исходный список после сортировки:", students)
    print("Пустой список:", make_rating([]))
if __name__ == "__main__":
    main()