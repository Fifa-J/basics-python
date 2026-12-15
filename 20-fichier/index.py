# Writing to files
with open("write.txt", "w") as file:
    file.write("Hello, App juge!")
    file.writelines(["Demo app juges ", "Create By Mafianart crew 301", "Best App for Jugements"])

# Reading Files
# with open("sample.txt", "r") as file:
#     content = file.read() # read() or readline() or readlines()
#     print(content)
    
# Using 'with' Statements for File Management and File close automaticaly

# Exception Handling: prevents the program from crashing due t o file-related errors

try:
    with open("file.tx", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File Not found")

