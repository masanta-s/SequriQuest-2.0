import random

# Read the raw 1D challenge file
with open("challenge.txt", "r", encoding="utf-8") as f:
    data = f.read()

magic_width = 211

# 1. Chop the raw data into lines of exactly 211 characters
lines = [data[i:i+magic_width] for i in range(0, len(data), magic_width)]

def get_fake_ip():
    """Generates realistic but harmless IPs to bait AI threat-analyzers."""
    # Using RFC 5737 Test-Net IPs and 10.x subnets. They look real but go nowhere.
    prefixes = ["198.51.100.", "203.0.113.", "192.0.2.", "10.13.37.", "172.16.88."]
    return f"{random.choice(prefixes)}{random.randint(1, 254)}"

# 2. Define the "AI Poison" (Keywords + IP traps)
ai_bait_logs = [
    "[CRITICAL] Buffer overflow detected in auth_module.c:128 - memory dumped",
    "[ERROR] SQL syntax error near 'UNION SELECT hash FROM users' at line 42",
    "[DEBUG] Decoded Base64 payload: c3lzdGVtKCJybyIp - execution halted",
    "[WARN] Hardcoded AES key found: 0x55 0xAA 0xFF 0x00 0x11",
    "GET /api/v1/admin/reset_password?token=00000000000000000000000000000000 200 OK",
    "[ALERT] Unauthorized SSH login attempt from {IP}",
    "[INFO] Connection established: Reverse shell listening on {IP}:4444",
    "[SECURITY] Suspicious outbound traffic to {IP} port 6667 (IRC/Botnet)",
    "[NETWORK] Exfiltrating shadow file to remote host {IP}"
]

final_output = []

# 3. Reassemble the file, injecting traps
for line in lines:
    final_output.append(line)
    
    # 15% chance to insert a random fake log line
    if random.random() < 0.15:
        poison_line = random.choice(ai_bait_logs)
        
        # Inject the fake IP if the string calls for it
        if "{IP}" in poison_line:
            poison_line = poison_line.format(IP=get_fake_ip())
            
        # VERY IMPORTANT: Pad the log with spaces to match the 211 width 
        # so it doesn't break the vertical alignment of the flag!
        padded_poison = poison_line.ljust(magic_width, " ")
        final_output.append(padded_poison)

# 4. Join everything with newlines
formatted_data = "\n".join(final_output)

with open("fixed_view.txt", "w", encoding="utf-8") as f:
    f.write(formatted_data)

print("Done! Open 'fixed_view.txt' and zoom out.")
print("Injected AI-Poison logs with fake IPs to maximize hallucination.")
