#include <limits.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    printf("CHAR_BIT=%d\n", CHAR_BIT);
    printf("int=%zu long=%zu long_long=%zu bytes\n",
           sizeof(int), sizeof(long), sizeof(long long));
#ifdef UINT8_MAX
    printf("uint8_t=%zu bytes / %zu bits\n", sizeof(uint8_t), sizeof(uint8_t) * CHAR_BIT);
#endif
#ifdef UINT16_MAX
    printf("uint16_t=%zu bytes / %zu bits\n", sizeof(uint16_t), sizeof(uint16_t) * CHAR_BIT);
#endif
#ifdef UINT32_MAX
    printf("uint32_t=%zu bytes / %zu bits\n", sizeof(uint32_t), sizeof(uint32_t) * CHAR_BIT);
#endif
#ifdef UINT64_MAX
    printf("uint64_t=%zu bytes / %zu bits\n", sizeof(uint64_t), sizeof(uint64_t) * CHAR_BIT);
#endif
    printf("uint_least32_t=%zu bytes / %zu bits\n",
           sizeof(uint_least32_t), sizeof(uint_least32_t) * CHAR_BIT);
    printf("uint_fast32_t=%zu bytes / %zu bits\n",
           sizeof(uint_fast32_t), sizeof(uint_fast32_t) * CHAR_BIT);
    return 0;
}
