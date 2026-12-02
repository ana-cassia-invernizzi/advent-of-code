import sys

from collections import Counter

def get_input_text(path_to_file):
    with open(path_to_file, "r") as file:
        file_content = file.read()

    return file_content

def get_input_lines(path_to_file):
    return path_to_file.split()

def get_input_mode(lines):
    list_of_lines = Counter(lines)

    mode = list_of_lines.most_common(3)

    return mode

def multply(mode):
    number_one = int(mode[0][0])
    number_two = int(mode[1][0])
    number_three = int(mode[2][0])

    return number_one * number_two * number_three

def main():
    path_to_file = sys.argv[1]

    file_content = get_input_text(path_to_file)
    lines = get_input_lines(file_content)
    mode = get_input_mode(lines)
    result = multply(mode)

    print(result)

main()
