from functions.get_file_content import get_file_content

def main(x):
    print(get_file_content("calculator", x))

test_list = ["lorem.txt", "main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]

for n in test_list:
    try:
        main(n)
    except Exception as e:
        print(e)