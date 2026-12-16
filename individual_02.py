if __name__ == "__main__":
    text = input("Введите текст: ")
    parts = []
    for index, char in enumerate(text):
        if index > 0 and text[index - 1] in "чЧщЩ":
            if char == "я":
                char = "а"
            elif char == "Я":
                char = "А"
        parts.append(char)
    result = "".join(parts)
    print(f"Результат: {result!r}")
