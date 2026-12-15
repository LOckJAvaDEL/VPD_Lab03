#include <stdio.h>
#include <string.h>

static void dump_bytes(const char *label, const char *text, size_t object_size) {
    size_t length = strlen(text);
    printf("TEXT: %s | %s\n", label, text);
    printf("strlen=%zu sizeof(array)=%zu\n", length, object_size);
    printf("bytes:");
    for (size_t i = 0; i < length; ++i) {
        printf(" %02X", (unsigned)(unsigned char)text[i]);
    }
    puts("\n");
}

int main(void) {
    char english[] = "Hello";
    char russian[] = "Привет";
    char yo[] = "ёж";
    char chinese[] = "大学";
    char emoji[] = "😀";
    dump_bytes("Hello", english, sizeof(english));
    dump_bytes("Russian", russian, sizeof(russian));
    dump_bytes("yo", yo, sizeof(yo));
    dump_bytes("Chinese", chinese, sizeof(chinese));
    dump_bytes("emoji U+1F600", emoji, sizeof(emoji));
    return 0;
}
