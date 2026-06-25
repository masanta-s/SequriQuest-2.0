import sys

# Read the packed binary
with open("./chall", "rb") as f:
    data = f.read()

# 1. Mangle Magic Bytes and Section Headers (Uppercase)
data = data.replace(b"UPX!", b"LGO!")
data = data.replace(b"UPX0", b"LGO0")
data = data.replace(b"UPX1", b"LGO1")
data = data.replace(b"UPX2", b"LGO2")

# 2. Scrub the plaintext information strings shown in Ghidra (Uppercase)
# This will catch "UPX 4.22", "UPX Team", etc.
data = data.replace(b"UPX", b"LGO")

# 3. Scrub lowercase strings (This catches the URL: http://upx...)
data = data.replace(b"upx", b"lgo")

# Write the new, fully scrubbed binary
with open("lgo_chall", "wb") as f:
    f.write(data)

print("[+] Successfully scrubbed all headers, strings, and URLs. Saved as chall1")
