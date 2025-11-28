import os

def list_directory(path='/'):
    try:
        entries = os.listdir(path)
        print(f"Contents of directory '{path}':")
        for entry in entries:
            print(entry)
    except FileNotFoundError:
        print(f"Error: Directory '{path}' not found.")
    except NotADirectoryError:
        print(f"Error: Path '{path}' is not a directory.")
    except PermissionError:
        print(f"Error: Permission denied for directory '{path}'.")
    except OSError as e:
        print(f"OS error: {e}")

if __name__ == "__main__":
    # Example: list current directory
    list_directory()
    # Or list a specific path
    # list_directory("/path/to/your/directory")
