def caesar_cipher_file(file_name, shift, direction):
    lines = []
    with open(file_name, 'r') as f:
        for line in f:
            lines.append(line)
    result = ""
    if direction == "right":
        shift_value = shift
    elif direction == "left":
        shift_value = -shift
    else:
        print("Nah, the direction need to be 'left' or 'right', try again pls.")
        return
    for line in lines:
        for c in line:
            if c.isupper():
                x = ord(c)
                y = (x + shift_value - 65) % 26 + 65
                result = result + chr(y)
            elif c.islower():
                x = ord(c)
                y = (x + shift_value - 97) % 26 + 97
                result = result + chr(y)
            elif c.isdigit():
                result = result + c
            else:
                result = result + c
    output_file = "encrypted_" + file_name
    with open(output_file, 'w') as f:
        f.write(result)
    print("The encryption has complete, congrats. Your new file has new name, is:", output_file)
caesar_cipher_file("input_3.txt", 3, "right")