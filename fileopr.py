file_read = open('D:/HTML/Codingal.txt','r')
print("File in read mode -")
print(file_read.read())
file_read.close()

n = int(input("How many characters to preview? "))
file = open("D:/HTML/Codingal.txt", "r")
print(file.read(n))
file.close()
print()
# PART 2 -- All Lines as a List
file = open("D:/HTML/Codingal.txt", "r")
lines = file.readlines()
file.close()
print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())
print()

word = input("Skip lines starting with:")
file = open("D:/HTML/Codingal.txt", "r")
for line in file:
    if line.startswith(word):
        print("skip ->, line.strip")
    else:
        print("keep ->, line.strip")
file.close()
print()