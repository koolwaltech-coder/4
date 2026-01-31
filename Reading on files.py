file = open('code.txt','r')
print(file.read())
file.close()

file = open('code.txt','r')
print("\n Read first line")
print(file.readline())
file.close()

file = open('code.txt','r')
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

file = open('code.txt','r')
print("\n Read all lines using loops")
for line in file:
    print(line)
file.close()