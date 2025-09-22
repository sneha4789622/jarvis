# read file

f = open("file.txt", "rb")
text = f.read()
print(text)
f.close()

# write file
f = open("file.txt", "a")
f.write("Hello, World!")
f.close()