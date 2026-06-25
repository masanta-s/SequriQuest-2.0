import random

# Flag must be exactly or at least 46 characters. 
FLAG = "IIITL{THE_SPATIAL_ANAMORPHIC_CIPHER_IS_SOLVED}" 

# 46 chars * 4 width = 184. We set the magic wrap width to 211.
MAGIC_WIDTH = 211 
HEIGHT = 20

# A custom 3x5 font map to draw the characters programmatically
FONT = {
    'I': ["###", ".#.", ".#.", ".#.", "###"],
    'T': ["###", ".#.", ".#.", ".#.", ".#."],
    'L': ["#..", "#..", "#..", "#..", "###"],
    '{': ["..#", ".#.", "#..", ".#.", "..#"],
    '}': ["#..", ".#.", "..#", ".#.", "#.."],
    'H': ["#.#", "#.#", "###", "#.#", "#.#"],
    'E': ["###", "#..", "###", "#..", "###"],
    '_': ["...", "...", "...", "...", "###"],
    'S': [".##", "#..", ".##", "..#", "##."],
    'P': ["##.", "#.#", "##.", "#..", "#.."],
    'A': [".#.", "#.#", "###", "#.#", "#.#"],
    'C': [".##", "#..", "#..", "#..", ".##"],
    'R': ["##.", "#.#", "##.", "#.#", "#.#"],
    'N': ["###", "#.#", "#.#", "#.#", "#.#"],
    'M': ["###", "###", "#.#", "#.#", "#.#"],
    'O': [".##", "#.#", "#.#", "#.#", ".##"],
    'V': ["#.#", "#.#", "#.#", "#.#", ".#."],
    'D': ["##.", "#.#", "#.#", "#.#", "##."]
}

def generate_challenge():
    print("Generating Anamorphic Cipher...")
    
    # We treat the text as a 1D array to simulate a 2D grid
    grid = ['-'] * (MAGIC_WIDTH * HEIGHT)
    
    start_x = 10  # Left margin
    start_y = 5   # Top margin
    
    # Draw the flag onto the 1D grid using math
    for char in FLAG:
        if char in FONT:
            pattern = FONT[char]
            for y, row in enumerate(pattern):
                for x, pixel in enumerate(row):
                    if pixel == '#':
                        # Convert 2D coordinates (x, y) to a 1D index
                        idx = (start_y + y) * MAGIC_WIDTH + (start_x + x)
                        if idx < len(grid):
                            grid[idx] = '#' # High contrast character
        
        start_x += 4 # Move cursor right for the next letter (3 width + 1 space)

    # Wrap the hidden message in thousands of characters of random noise
    # We use random dashes and equals signs to create a "static" texture
    noise_pool = ['-', '-', '-', '=', '-'] 
    prefix_noise = [random.choice(noise_pool) for _ in range(MAGIC_WIDTH * 150)]
    suffix_noise = [random.choice(noise_pool) for _ in range(MAGIC_WIDTH * 150)]
    
    # The final payload is ONE SINGLE STRING. No newlines (\n).
    final_string = "".join(prefix_noise + grid + suffix_noise)
    
    with open("challenge.txt", "w", encoding="utf-8") as f:
        f.write(final_string)

    print("Success! 'challenge.txt' generated.")
    print(f"To solve: Turn ON Word Wrap in Notepad/VS Code and resize the window to exactly {MAGIC_WIDTH} characters wide.")

if __name__ == "__main__":
    generate_challenge()
