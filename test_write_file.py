from functions.write_file import write_file

def main(x, y):
    print(write_file("calculator", x, y))

test_list = [("lorem.txt", "wait, this isn't lorem ipsum"), ("pkg/morelorem.txt", "lorem ipsum dolor sit amet"), ("/tmp/temp.txt", "this should not be allowed")]

for path, content in test_list:
    try:
        main(path, content)
    except Exception as e:
        print(e)