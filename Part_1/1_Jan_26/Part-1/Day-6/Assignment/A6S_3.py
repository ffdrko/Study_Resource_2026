file = open("1_Jan_26/Day-6/File/essay.txt", "r")
content = file.read()

word_count = len(content)

print(f"The file contains {word_count} characters.")