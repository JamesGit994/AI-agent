from functions.get_files_info import get_files_info

def testing_func(x, y):
    print(f"Result for {x} directory::")
    print(get_files_info("calculator", f"{y}"))

testing_list = [("current", "."), ("'pkg'", "pkg"), ("'/bin'", "/bin"), ("'../'", "../")]

for n, i in testing_list:
    try:
        testing_func(n, i)

    except Exception as e:
        print(e)
