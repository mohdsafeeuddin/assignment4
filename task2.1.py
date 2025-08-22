# Step 1: Write user input to the file
user_text = input("Enter some text to write to the file: ")

with open("output.txt", "w") as file:   # "w" mode overwrites file
    file.write(user_text + "\n")

# Step 2: Append more data
extra_text = input("Enter some extra text to append to the file: ")

with open("output.txt", "a") as file:   # "a" mode appends data
    file.write(extra_text + "\n")

# Step 3: Read and display the final content
print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    for line in file:
        print(line.strip())
