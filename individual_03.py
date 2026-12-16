if __name__ == "__main__":
    first = "прроцесор"
    first = first[:2] + first[3:]
    first = first[:5] + "с" + first[5:]
    second = "теекстовыйфайл"
    second = second[:2] + second[3:]
    second = second[:9] + " " + second[9:]
    third = "програма и аллгоритм"
    third = third[:7] + "м" + third[7:]
    third = third[:13] + third[14:]
    fourth = "процесор и паммять"
    fourth = fourth[:5] + "с" + fourth[5:]
    fourth = fourth[:14] + fourth[15:]
    print(f"прроцесор -> {first}")
    print(f"теекстовыйфайл -> {second}")
    print(f"програма и аллгоритм -> {third}")
    print(f"процесор и паммять -> {fourth}")
