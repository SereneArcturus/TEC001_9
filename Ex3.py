def average_score_file(file_name):
    lines = []
    with open(file_name, 'r') as f:
        for line in f:
            lines.append(line)
    total = 0
    count = 0
    for line in lines:
        if line.strip() != "":
            parts = line.split(",")
            if len(parts) < 2:
                continue  
            name = parts[0]
            score = float(parts[1])
            total = total + score
            count = count + 1
    if count == 0:
        return 0
    return total / count
avg = average_score_file("scores.txt")
print("The average score that students received from your file is:", avg)