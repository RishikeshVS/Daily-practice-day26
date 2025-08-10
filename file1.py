import os

# creating a file

with open("sample.txt","w") as file:
    file.write("Hello hai good morning \n")
print("File created and data written")

# reading a file

with open("sample.txt","r") as file:
    content=file.read()
print("File content:")
print(content)

# updating a file(a-append)

with open("sample.txt","a") as file:
    file.write("Extra line added \n")
print("Data appended to the file")

with open("sample.txt","r") as file:
    content=file.read()
print("File content after update:")
print(content)

# deleting a file

if os.path.exists("sample.txt"):
    os.remove("sample.txt")
    print("File deleted successfullyy")
else:
    print("File does not exist")
