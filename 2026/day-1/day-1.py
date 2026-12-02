import sys

from collections import Counter

def get_input_text(path_to_file):
    with open(path_to_file, "r") as file:
        file_content = file.read()

    return file_content

def get_most_often_ids(file_content):
    lines = Counter(file_content.split())

    most_often_ids = lines.most_common(3)

    if len(most_often_ids) < 3:
        print("Esse arquivo não possui três ids qua aparecem mais de uma vez")

    number_one = int(most_often_ids[0][0])
    number_two = int(most_often_ids[1][0])
    number_three = int(most_often_ids[2][0])

    return number_one * number_two * number_three

def main():
    if len(sys.argv) != 2:
        print("Precisa indicar o arquivo para ser lido")
        sys.exit(1)

    file = sys.argv[1]

    file_content = get_input_text(file)
    result = get_most_often_ids(file_content)

    print(result)

if __name__ == "__main__":
    main()
