from PIL import Image

def embed_flag():
    # Your exact filenames
    image_path = "Monkey.png"
    text_file_path = "flag.txt"
    output_path = "Monkey_stego.png"

    print(f"[*] Loading {image_path} and {text_file_path}...")
    
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()

    with open(text_file_path, "r") as f:
        text = f.read()

    # Convert flag to binary and add a null byte terminator for zsteg
    binary_text = ''.join(format(ord(char), '08b') for char in text) + '00000000'
    data_len = len(binary_text)
    data_idx = 0

    print(f"[*] Injecting {data_len} bits into the Least Significant Bits...")

    for y in range(img.height):
        for x in range(img.width):
            if data_idx < data_len:
                r, g, b = pixels[x, y]
                
                if data_idx < data_len:
                    r = (r & ~1) | int(binary_text[data_idx])
                    data_idx += 1
                if data_idx < data_len:
                    g = (g & ~1) | int(binary_text[data_idx])
                    data_idx += 1
                if data_idx < data_len:
                    b = (b & ~1) | int(binary_text[data_idx])
                    data_idx += 1

                pixels[x, y] = (r, g, b)
            else:
                break
        if data_idx >= data_len:
            break

    img.save(output_path)
    print(f"[+] Done! Your zsteg-ready image is saved as {output_path}")

if __name__ == "__main__":
    embed_flag()
