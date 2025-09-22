from functions.get_files_info import get_files_info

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

if __name__ == "__main__":
    test_get_files_info()
