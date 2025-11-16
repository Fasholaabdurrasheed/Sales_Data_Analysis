

f = open("demo.txt",'a')
f.write("now the file has more content!")
f = open("demo.txt", "r")
print(f.read())
f.close()
file = open("myFile.txt", "x")
print(file.read())