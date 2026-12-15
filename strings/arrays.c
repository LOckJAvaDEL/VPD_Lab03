#include <stdio.h>

int main(void) {
    char a[] = {'H', 'e', 'l', 'l', 'o'};
    short b[] = {'H', 'e', 'l', 'l', 'o'};
    int c[] = {'H', 'e', 'l', 'l', 'o'};
    unsigned long long d[] = {'H', 'e', 'l', 'l', 'o'};
    for (size_t i = 0; i < sizeof(a) / sizeof(a[0]); ++i) {
        putchar((unsigned char)a[i]);
    }
    putchar('\n');
    for (size_t i = 0; i < sizeof(b) / sizeof(b[0]); ++i) {
        putchar((unsigned char)b[i]);
    }
    putchar('\n');
    for (size_t i = 0; i < sizeof(c) / sizeof(c[0]); ++i) {
        putchar((unsigned char)c[i]);
    }
    putchar('\n');
    for (size_t i = 0; i < sizeof(d) / sizeof(d[0]); ++i) {
        putchar((unsigned char)d[i]);
    }
    putchar('\n');
    printf("char=%zu short=%zu int=%zu unsigned_long_long=%zu\n",
           sizeof(a), sizeof(b), sizeof(c), sizeof(d));
    puts("Five elements, no NUL terminator: even a is not a C string here.");
    return 0;
}
