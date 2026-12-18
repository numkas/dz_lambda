def make_rating(students):
    return sorted(students, key=lambda s: (-s[1], s[0].lower()))                #ШПИРГАЛКА
def main():                                                                     #sorted() - cjhnbhjdrf gj rk,xe
    students = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]        #.lower() - переводит все буквы в строчные
    print(make_rating(students))
    print(students)
    print(make_rating([]))
if __name__ == "__main__":
    main()