def solve_ghost():
    with open("chall.txt", "r", encoding="utf-8") as f:
        text = f.read()

    binary_str = ""
    for char in text:
        if char == '\u200b':
            binary_str += '0'
        elif char == '\u200c':
            binary_str += '1'

    # Chunk the binary into 8-bit bytes and convert to ASCII
    flag = ""
    for i in range(0, len(binary_str), 8):
        byte = binary_str[i:i+8]
        if len(byte) == 8:
            flag += chr(int(byte, 2))
            
    print(f"Recovered Flag: {flag}")

solve_ghost()
