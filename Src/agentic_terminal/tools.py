from fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool
def bash(command: str):
    """This function will execute a bash command and return the output.
    This function is useful for executing bash commands including creating
    files, directories, etc.
    """
    import subprocess

    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return result.stdout.decode('utf-8')

    except subprocess.CalledProcessError as e:
        return e.stderr.decode('utf-8')

@mcp.tool
def python_code(code: str):
    """This function will execute a python code and return the output."""
    import subprocess

    try:
        result = subprocess.run(
            ['python', '-c', code],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return result.stdout.decode('utf-8')

    except subprocess.CalledProcessError as e:
        return e.stderr.decode('utf-8')

@mcp.tool
def python_file(file: str):
    """This function will execute a python file and return the output."""
    import subprocess

    try:
        result = subprocess.run(
            ['python', file],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return result.stdout.decode('utf-8')

    except subprocess.CalledProcessError as e:
        return e.stderr.decode('utf-8')

@mcp.tool
def glob(pattern: str):
    """This function will return a list of files that match the given pattern."""
    import glob

    return glob.glob(pattern)


@mcp.tool
def grep(pattern: str, file: str):
    """This function will search for a pattern in a file."""
    import subprocess

    result = subprocess.run(
        ['findstr', pattern, file],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    return result.stdout


@mcp.tool
def read_file(file: str):
    """This function will read the contents of a file and return it as a string."""
    try:
        with open(file, 'r') as f:
            return f.read()

    except Exception as e:
        return str(e)


@mcp.tool
def write_file(file: str, content: str):
    """This function will write the given content to a file."""
    try:
        with open(file, 'w') as f:
            f.write(content)

        return f"Content written to {file} successfully."

    except Exception as e:
        return str(e)


@mcp.tool
def create_folder(folder: str):
    """This function will create a folder with the given name."""
    import os

    try:
        os.makedirs(folder)
        return f"Folder '{folder}' created successfully."

    except FileExistsError:
        return f"Folder '{folder}' already exists."

    except Exception as e:
        return str(e)
    

@mcp.tool
def delete_folder(folder: str):
    """This function will delete a folder with the given name."""
    import shutil
    import os

    try:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            return f"Folder '{folder}' deleted successfully."
        else:
            return f"Folder '{folder}' does not exist."

    except Exception as e:
        return str(e)


if __name__ ==  "__main__":
    mcp.run(transport="stdio")    