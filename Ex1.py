def count_lines_file(file_name):
    count = 0
    with open(file_name, 'r') as f:
        for line in f:
            if line.strip() != "":
                count = count + 1
    return count
result = count_lines_file("input.txt")
print("The number of non-empty lines in the file is:", result)