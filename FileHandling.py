with open("sample.txt", "w") as file:
    file.write("Python Programming Solutions")

with open("sample.txt", "r") as file:
    content = file.read()

print(content)
