import sys

# Read the cloaked binary
with open("./chall1", "rb") as f:
    data = f.read()

# Reverse the process: Replace all LGO markers back to UPX
data = data.replace(b"LGO!", b"UPX!")
data = data.replace(b"LGO0", b"UPX0")
data = data.replace(b"LGO1", b"UPX1")
data = data.replace(b"LGO2", b"UPX2")

# Catch the remaining plaintext strings we scrubbed
data = data.replace(b"LGO", b"UPX")

# Write the restored, unpackable binary
with open("chall_restored", "wb") as f:
    f.write(data)

print("[+] Successfully restored headers and strings. Saved as chall_restored")
print("[!] You can now unpack it using: upx -d chall_restored")
