import os

def read_file(filepath: str) -> str:
    """Reads the contents of a file.
    
    Args:
        filepath: The path to the file to read.
        
    Returns:
        The contents of the file, or an error message if the file cannot be read.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file {filepath}: {str(e)}"

def write_file(filepath: str, content: str) -> str:
    """Writes content to a file, creating directories if necessary.
    
    Args:
        filepath: The path to the file to write to.
        content: The content to write to the file.
        
    Returns:
        A success message or an error message if the file cannot be written.
    """
    try:
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Successfully wrote to {filepath}"
    except Exception as e:
        return f"Error writing to file {filepath}: {str(e)}"

def list_directory(dirpath: str) -> str:
    """Lists the files and directories in a given path.
    
    Args:
        dirpath: The path to the directory to list.
        
    Returns:
        A newline-separated list of items in the directory, or an error message.
    """
    try:
        items = os.listdir(dirpath)
        return "\n".join(items) if items else f"Directory {dirpath} is empty."
    except Exception as e:
        return f"Error listing directory {dirpath}: {str(e)}"
