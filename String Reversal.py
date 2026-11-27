def rev_name():
    for i in name:
        name1 = name[::-1]
        print(name1)
        break
name = input("Enter a word: ")
rev_name()