if __name__ == "__main__":
    text = input("Введите предложение: ")
    first = input("Первый символ: ")
    second = input("Второй символ: ")
    found = []
    for char in text:
        if char == first or char == second:
            found.append(char)
    if found:
        print("Найденные символы:")
        print("\n".join(found))
    else:
        print("Не найдено")
