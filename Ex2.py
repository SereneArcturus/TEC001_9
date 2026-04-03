def find_keyword_lines_file(file_name, keyword):
    lines = []
    with open(file_name, 'r') as f:
        for line in f:
            lines.append(line)
    result = []
    keyword = keyword.strip().lower()  
    for i in range(len(lines)):
        line = lines[i].strip().lower()  
        if keyword in line:  
            result.append(i + 1)  
    return result
found_lines = find_keyword_lines_file("input_2.txt", "abc")
print("These are lines that has your keyword:", found_lines)