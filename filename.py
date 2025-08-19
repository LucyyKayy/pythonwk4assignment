# File Read, Modify & Write with Error Handling

# Ask the user for a filename
filename = input("Enter the filename to read: ")

try:
    # Try to open and read the file
    with open(filename, "r") as file:
        content = file.read()
        print("File read successfully!\n")

    # Modify the content (example: make everything uppercase)
    modified_content = content.upper()

    # Write the modified content into a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"Modified content saved as {new_filename}")

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
except Exception as e:
    print("An unexpected error occurred:", e)
