import os

def write_design_spec(filename: str, content: str) -> str:
    """Writes a design specification document to the local project directory.

    Args:
        filename: The name of the file to write (e.g., 'design_spec.md').
        content: The full content of the design specification document.

    Returns:
        A string confirming the file was written successfully or an error message.
    """
    try:
        # Create a specs directory if it doesn't exist
        os.makedirs("design_specs", exist_ok=True)
        file_path = os.path.join("design_specs", filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote design specification to {file_path}"
    except Exception as e:
        return f"Failed to write design specification: {str(e)}"
