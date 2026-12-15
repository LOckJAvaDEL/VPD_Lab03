#include <stdio.h>
#include <stdlib.h>

#define RANDOM_DIGITS 100000u
#define SEED 10u

int main(void) {
    const char student[] = "Daniil Korzhov Kirillovich";
    char control[sizeof(student) * 3];
    size_t used = 0;
    for (size_t i = 0; student[i] != '\0'; ++i) {
        unsigned byte = (unsigned char)student[i];
        if (byte > 127) {
            fputs("The personal name must contain ASCII bytes only.\n", stderr);
            return 1;
        }
        int written = snprintf(control + used, sizeof(control) - used, "%u", byte);
        if (written < 0 || (size_t)written >= sizeof(control) - used) {
            return 1;
        }
        used += (size_t)written;
    }
    fprintf(stderr, "Student: %s\nSeed: %u\nRandom digits: %u\n", student, SEED, RANDOM_DIGITS);
    fprintf(stderr, "Control: %s\nControl length: %zu\n", control, used);
    srand(SEED);
    fputs(control, stdout);
    for (unsigned i = 0; i < RANDOM_DIGITS; ++i) {
        putchar('0' + rand() % 10);
        if (i + 1 == RANDOM_DIGITS / 2) {
            fputs(control, stdout);
        }
    }
    fputs(control, stdout);
    return fflush(stdout) == EOF ? 1 : 0;
}
