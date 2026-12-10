from functions.writeFile import writeFile

print(writeFile("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print(writeFile("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print(writeFile("calculator", "/tmp/temp.txt", "this should not be allowed"))
