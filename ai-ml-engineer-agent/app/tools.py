import os
import subprocess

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

def execute_command(command: str) -> str:
    """Executes a shell command locally.
    
    Args:
        command: The shell command to execute.
        
    Returns:
        The combined stdout and stderr of the command execution.
    """
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        output = result.stdout
        if result.stderr:
            output += f"\nSTDERR:\n{result.stderr}"
        if result.returncode != 0:
            output = f"Command failed with exit code {result.returncode}.\nOutput:\n{output}"
        return output if output else "Command executed successfully with no output."
    except Exception as e:
        return f"Error executing command: {str(e)}"
