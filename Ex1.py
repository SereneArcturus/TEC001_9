def count_lines_input():
    print("Type text you want to count here - remember to type END to finish:")
    count = 0
    while True:
        line = input()
        if line == "END": 
            break
        if line.strip() != "":  
            count = count + 1
    return count
result = count_lines_input()
print("The number of non-empty lines in your text is:", result)