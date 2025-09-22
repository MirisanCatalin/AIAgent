from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


def test_get_files_info():
    trying = get_files_info("calculator", ".")
    print("Result for current directory:")
    print(trying)

    trying = get_files_info("calculator", "pkg")
    print("\nResult for 'pkg' directory:")
    print(trying)

    trying = get_files_info("calculator", "/bin")
    print("\nResult for '/bin' directory (should be error):")
    print(trying)

    trying = get_files_info("calculator", "../")
    print("\nResult for '../' directory (should be error):")
    print(trying)


def test_get_files_content():
    trying = get_file_content("calculator", "lorem.txt")
    print("Result for 'lorem.txt':")
    print(trying)

    trying = get_file_content("calculator", "main.py")
    print("\nResult for 'main.py':")
    print(trying)

    trying = get_file_content("calculator", "pkg/calculator.py")
    print("\nResult for 'pkg/calculator.py':")
    print(trying)

    trying = get_file_content("calculator", "/bin/cat")
    print("\nResult for '/bin/cat' (should be error):")
    print(trying)

    trying = get_file_content("calculator", "pkg/does_not_exist.py") 
    print("\nResult for non-existent file (should be error):")
    print(trying)


def test_write_file():
    trying = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print("Result for writing to 'lorem.txt':")
    print(trying)

    trying = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print("\nResult for writing to 'pkg/morelorem.txt':")
    print(trying)

    trying = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print("\nResult for writing to '/tmp/temp.txt' (should be error):")
    print(trying)


def test_run_python_file():
    result = run_python_file("calculator", "main.py")
    print(result)

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)

    result = run_python_file("calculator", "tests.py")
    print(result)

    result = run_python_file("calculator", "../main.py")
    print(result)

    result = run_python_file("calculator", "nonexistent.py")
    print(result)

if __name__ == "__main__":
    test_run_python_file()
