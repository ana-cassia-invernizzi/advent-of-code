import sys

from collections import Counter

def get_input_text(path_to_file):
    with open(path_to_file, "r") as file:
        file_content = file.read()

    return file_content

def get_text_lines(file_content):
    return Counter(file_content.split())

def get_most_often_ids(lines):
    most_often_ids = lines.most_common(3)

    number_one = int(most_often_ids[0][0])
    number_two = int(most_often_ids[1][0])
    number_three = int(most_often_ids[2][0])

    return number_one * number_two * number_three

def get_least_often_ids(lines):
    least_often_ids = lines.most_common()[-3:]

    number_one = int(least_often_ids[0][0])
    number_two = int(least_often_ids[1][0])
    number_three = int(least_often_ids[2][0])

    return number_one * number_two * number_three

def main():
    if len(sys.argv) != 2:
        print("Precisa indicar o arquivo para ser lido")
        sys.exit(1)

    file = sys.argv[1]

    file_content = get_input_text(file)
    lines = get_text_lines(file_content)

    most_often_result = get_most_often_ids(lines)
    least_often_result = get_least_often_ids(lines)

    print(f"Multiply of the most often: {most_often_result}")
    print(f"Multiply of the least often: {least_often_result}")

if __name__ == "__main__":
    main()
