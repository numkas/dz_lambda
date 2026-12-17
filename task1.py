def clean_names(text):
    a = text.strip()                #ШПИРГАЛКА
    if text == "":                  #.sTRip() - убирает пробелы в конце и начале
        return ""                   #.sPLit() - делит строку по пробелаи и возвращает список слов
    b = text.split()                #.append - добавляет в список
    c = []                          #.title() - делает первую букву заглавной остальные строчными
    for w in b:                     #.join(c) - склеивает элементы списка
        c.append(w.title())
    return ", ".join(c)
def main():
    t = ["  аННА    иВАН   МАРИЯ  ",
        " пЕТР ",
        "     "]
    for s in t:
        print(clean_names(s))
if __name__ == "__main__":
    main()