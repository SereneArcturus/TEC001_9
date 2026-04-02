def find_keyword_lines():
    print("Type text you want here - remember to type END to finish:")
    lines = []
    while True:
        line = input()
        if line == "END":
            break
        lines.append(line)
    keyword = input("Type the keyword you want to search here: ")
    result = []
    for i in range(len(lines)):
        if keyword in lines[i]:
            result.append(i + 1)  
    return result
found_lines = find_keyword_lines()
print("Your keyword have been found in these lines:", found_lines)