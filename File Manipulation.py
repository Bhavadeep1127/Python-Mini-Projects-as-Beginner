try:
    file = open("sample.txt", "r")
    words = file.read().split()
    word_count = {}
    for word in words:
        word = word.lower()
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    file.close()
    for word in sorted(word_count):
        print(word, ":", word_count[word])
except FileNotFoundError:
    print("File not found.")