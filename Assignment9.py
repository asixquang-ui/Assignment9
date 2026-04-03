#1
def count_lines(filename):
    count = 0
    with open(filename, 'r') as file:
        for line in file:
            if line.strip() != "":  # ignore blank lines
                count += 1
    return count

#2
def find_keyword_lines(filename, keyword):
    result = []
    with open(filename, 'r') as file:
        for i, line in enumerate(file, start=1):  # 1-based index
            if keyword in line:
                result.append(i)
    return result

#3
def average_score(filename):
    total = 0
    count = 0
    
    with open(filename, 'r') as file:
        for line in file:
            if line.strip() == "":
                continue
            name, score = line.strip().split(',')
            total += float(score)
            count += 1
    
    return total / count if count > 0 else 0

#4
def caesar_cipher(filename, shift, direction):
    if direction == "left":
        shift = -shift
    
    result = ""
    
    with open(filename, 'r') as file:
        text = file.read()
    
    for char in text:
        if char.isupper():
            y = (ord(char) + shift - 65) % 26 + 65
            result += chr(y)
        elif char.islower():
            y = (ord(char) + shift - 97) % 26 + 97
            result += chr(y)
        else:
            result += char  # keep numbers, spaces, symbols
    
    # save result to new file
    output_file = "ciphertext.txt"
    with open(output_file, 'w') as file:
        file.write(result)
    
    return output_file