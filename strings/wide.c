#include <stdio.h>
#include <wchar.h>

int main(void) {
    wchar_t english[] = L"Hello";
    wchar_t russian[] = L"Привет";
    wchar_t emoji[] = L"\U0001F600";
    printf("sizeof(wchar_t)=%zu\n", sizeof(wchar_t));
    printf("Hello: sizeof(array)=%zu wcslen=%zu\n", sizeof(english), wcslen(english));
    printf("Russian: sizeof(array)=%zu wcslen=%zu\n", sizeof(russian), wcslen(russian));
    printf("U+1F600: sizeof(array)=%zu wcslen=%zu\n", sizeof(emoji), wcslen(emoji));
    puts("wcslen counts wchar_t elements before NUL, not visible graphemes.");
    return 0;
}
