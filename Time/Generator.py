def generate_challenge():
    flag = "IIITL{T0K3N1Z3R5_C4NT_S33_GH0ST5}"
    
    # A boring cover text that distracts the AI
    cover_text = (
        "Cryptography is the practice and study of techniques for secure communication "
        "in the presence of adversarial behavior. More broadly, cryptography is about "
        "constructing and analyzing protocols that prevent third parties or the public "
        "from reading private messages."
    )
    
    # Convert flag to binary
    binary_flag = ''.join(format(ord(c), '08b') for c in flag)
    
    # Map 0s to Zero-Width Space (\u200b) and 1s to Zero-Width Non-Joiner (\u200c)
    hidden_payload = binary_flag.replace('0', '\u200b').replace('1', '\u200c')
    
    # Inject the invisible payload directly after the first character
    infected_text = cover_text[0] + hidden_payload + cover_text[1:]
    
    # Save it to a file
    with open("intercepted_message.txt", "w", encoding="utf-8") as f:
        f.write(infected_text)
        
    print("Challenge generated! Send 'intercepted_message.txt' to your juniors.")

generate_challenge()
