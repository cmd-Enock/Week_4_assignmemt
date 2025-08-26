def error_handling_lab():
    filename = input("Enter the filename to open: ")

    try:
        with open(filename, 'r') as file:
            content = file.read()
        print("File content successfully read.")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except IOError:
        print(f"Error: Could not read the file '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

