def file_read_write():
    filename = input("Enter the filename to read: ")
    new_filename = "modified_" + filename

    with open(filename, 'r') as file:
        content = file.read()

    modified_content = content.upper()

    with open(new_filename, 'w') as new_file:
        new_file.write(modified_content)

    print(f"Modified file saved as '{new_filename}'.")

file_read_write()
