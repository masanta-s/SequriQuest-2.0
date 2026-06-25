#include <iostream>
#include <string>

using namespace std;

char get_matrix_byte(int index) {
    switch (index) {
        case 0: return (0x55 ^ 0x6f);
        case 1: return (0xa1 ^ 0x62);
        case 2: return (0xfd ^ 0x16);
        case 3: return (0xb4 ^ 0x5f);
        case 4: return (0xd8 ^ 0x4b);
        case 5: return (0x70 ^ 0xf1);
        case 6: return (0x82 ^ 0xf1);
        case 7: return (0x50 ^ 0x43);
        case 8: return (0x3f ^ 0x60);
        case 9: return (0xff ^ 0xd7);
        case 10: return (0xae ^ 0xf5);
        case 11: return (0x29 ^ 0xce);
        case 12: return (0x25 ^ 0xed);
        case 13: return (0x61 ^ 0xdb);
        case 14: return (0x44 ^ 0xa4);
        case 15: return (0x12 ^ 0xfa);
        case 16: return (0xc5 ^ 0x4a);
        case 17: return (0x5a ^ 0xa3);
        case 18: return (0x8a ^ 0x6c);
        case 19: return (0xfd ^ 0x46);
        case 20: return (0x77 ^ 0x8b);
        case 21: return (0x93 ^ 0x3b);
        case 22: return (0x6e ^ 0xd3);
        case 23: return (0x50 ^ 0x9f);
        case 24: return (0x76 ^ 0xbc);
        case 25: return (0x62 ^ 0x48);
        case 26: return (0x5a ^ 0x3f);
        case 27: return (0x5f ^ 0x28);
        case 28: return (0x24 ^ 0x77);
        case 29: return (0xc4 ^ 0x9d);
        case 30: return (0xec ^ 0xa5);
        case 31: return (0x79 ^ 0x6c);
        case 32: return (0x66 ^ 0x86);
        case 33: return (0xe9 ^ 0x50);
        case 34: return (0x2e ^ 0x82);
        case 35: return (0x3e ^ 0xde);
        case 36: return (0x5a ^ 0x83);
        case 37: return (0xb0 ^ 0x3a);
        case 38: return (0x8f ^ 0x44);
        case 39: return (0x99 ^ 0x50);
        case 40: return (0xaf ^ 0x00);
        case 41: return (0x3d ^ 0xf8);
        case 42: return (0xc2 ^ 0x31);
        case 43: return (0xd4 ^ 0x72);
        case 44: return (0x9e ^ 0xd4);
        default: return 0x00;
    }
}

int main() {
    // We use unsigned char for the key to ensure the bitwise math matches 
    // exactly what happens in memory without accidental sign-extension.
    unsigned char key = 0x73; 
    string flag = "";
    
    cout << "[*] Extracting Matrix Bytes..." << endl;
    cout << "[*] Reversing Key Algorithm..." << endl;
    
    for (int i = 0; i < 45; ++i) {
        // 1. Get the byte from the vault
        unsigned char matrix_byte = get_matrix_byte(i);
        
        // 2. XOR it with the current key
        char decrypted_char = matrix_byte ^ key;
        flag.push_back(decrypted_char);
        
        // 3. Generate the next key
        key = ((key + 0x17) ^ (i * 3)) & 0xFF;
    }
    
    cout << "\n[SUCCESS] Flag Decrypted Instantly:" << endl;
    cout << flag << endl;
    
    return 0;
}
