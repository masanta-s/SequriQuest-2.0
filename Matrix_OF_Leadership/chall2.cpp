#include <iostream>
#include <string>
#include <thread>
#include <chrono>

using namespace std;

// The Encrypted Vault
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
    cout << "======================The Matrix of Leadership======================" << endl;
    cout << "You are Prime, our last descendant. With courage and with sacrifice, the virtues of a Leader -- A Leader worthy of our secret. The Matrix of Leadership is not found; it is earned, and only a Prime can decrypt it. Merge the Matrix with your spark. It is, and always has been, your destiny.\n\n";
    auto time_start = chrono::steady_clock::now();
    this_thread::sleep_for(chrono::hours(24));
    auto time_end = chrono::steady_clock::now();
    int time_penalty = chrono::duration_cast<chrono::seconds>(time_end - time_start).count();
    char key = 0x73;
    string str1 = "";
    for (int i = 0; i < 45; ++i) {
        char ch1 = (get_matrix_byte(i) ^ key) - time_penalty;
        str1.push_back(ch1);
        key = ((key + 0x17) ^ (i * 3)) & 0xFF;
    }
    cout << "All my Fuckin’ life, I never did a thing worth doing until now. Take my parts, Prime, and you will have a power you’ve never known. Fulfill your destiny." << endl;
    cout << "\n[DECRYPTED FLAG]: " << str1 << endl;

    return 0;
}