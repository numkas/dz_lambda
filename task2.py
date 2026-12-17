def parse_item(line):
    a = line.split("|")                                #ШПИРГАЛКА
    if len(a) != 3:                                 #.sPLit() - делит строку по пробелаи и возвращает список слов
        return None                                 #.sTRip() - убирает пробелы в конце и начале
    nomer = a[0].strip()                            #.isdigit() - проверяет состоит ли строка только из цифр
    nazva = a[1].strip()                            #.upper() - делает строку полностью из заглавных букв
    kolvo = a[2].strip()
    if nomer == "" or nazva == "" or kolvo == "":
        return None
    if not kolvo.isdigit():
        return None

    c = int(kolvo)
    if c <= 0:
        return None
    return (nomer.upper(), nazva, c)
def main():
    s = [" bk-12 | Тетрадь | 4 ",
            " pen-1|Ручка|0",
            "a-3|Ластик|два",
            "x-2|Папка"]
    for t in s:
        print(parse_item(t))
if __name__ == "__main__":
    main()