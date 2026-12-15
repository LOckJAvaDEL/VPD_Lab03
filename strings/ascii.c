#include <stdio.h>
#include <string.h>

int main(void) {
    char text[] = "Hello";
    size_t length = strlen(text);
    printf("Text: %s\n", text);
    printf("sizeof(text): %zu\n", sizeof(text));
    printf("strlen(text): %zu\n", length);
    for (size_t i = 0; i < sizeof(text); ++i) {
        unsigned byte = (unsigned char)text[i];
        if (byte == 0) {
            printf("[%zu] '\\0' -> %u -> 0x%02X\n", i, byte, byte);
        } else {
            printf("[%zu] '%c' -> %u -> 0x%02X\n", i, text[i], byte, byte);
        }
    }
    return sizeof(text) == length + 1 ? 0 : 1;
}
