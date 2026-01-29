from functions.get_files_info import get_files_info

def testing_func(x):
    print(f"Result for {x[0]} directory::")
    print(get_files_info("calculator", f"{x[1]}"))

testing_list = [("current", "."), ("'pkg'", "pkg"), ("'/bin'", "/bin"), ("'../'", "../")]

for n in testing_list:
    try:
        testing_func(n)

    except Exception as e:
        print(e)





# try:
#     print("Result for current directory::")
#     print(get_files_info("calculator", "."))

#     print("Result for 'pkg' directory::")
#     print(get_files_info("calculator", "pkg"))

#     print("Result for '/bin' directory::")
#     print(get_files_info("calculator", "/bin"))

#     print("Result for '../' directory::")
#     print(get_files_info("calculator", "../"))

# except Exception as e:
#     print(e)