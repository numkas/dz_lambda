def select_orders(codes):
    a = list(filter(lambda c: len(c.strip()) == 8 and c.strip().upper()[:4] == "ORD-" and c.strip().upper()[4:].isdigit(),codes))
    return [c.strip().upper() for c in a]
def main():
    b = [" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]               #ШПИРГАЛКА
    print(select_orders(b))                                                        #filter() - отбирает элементы по заданным условиям
    c = []                                                                         #.isdigit() - проверяет состоит ли строка только из цифр
    print(select_orders(c))
if __name__ == "__main__":
    main()