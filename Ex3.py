def average_score_input():
    print("Type student name and score here - use this format: name,score, and remember to type END to finish:")
    lines = []
    while True:
        line = input()
        if line == "END":
            break
        lines.append(line)
    total = 0
    count = 0
    for line in lines:
        if line.strip() != "":
            parts = line.split(",")
            name = parts[0]
            score = float(parts[1])
            total = total + score
            count = count + 1
    if count == 0:
        return 0
    return total / count
avg = average_score_input()
print("The average score that students received from your text is:", avg)