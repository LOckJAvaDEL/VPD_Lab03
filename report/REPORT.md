# Лабораторная работа № 3

Коржов Даниил Кириллович, группа 103, номер 10.

Строки, кодировки, Base64, регулярные выражения и URI. Контрольный запуск 15.12.2026.

## Окружение

```json
{
  "os": "Windows-11-10.0.26300-SP0",
  "python": "3.12.14",
  "compiler": "gcc.exe (MinGW-W64 x86_64-ucrt-posix-seh, built by Brecht Sanders, r3) 16.2.0",
  "target": "x86_64-w64-mingw32",
  "node": "v24.22.1",
  "source_encoding": "UTF-8",
  "execution_encoding": "UTF-8",
  "wchar_t_bytes": 2
}
```

## Строки UTF-8 и UTF-32

| Текст | strlen / байты UTF-8 | sizeof массива C | UTF-32 LE/BE без BOM | Байты UTF-8 |
|---|---:|---:|---:|---|
| Hello | 5 | 6 | 20 | 48 65 6c 6c 6f |
| Привет | 12 | 13 | 24 | d0 9f d1 80 d0 b8 d0 b2 d0 b5 d1 82 |
| ёж | 4 | 5 | 8 | d1 91 d0 b6 |
| 大学 | 6 | 7 | 8 | e5 a4 a7 e5 ad a6 |
| 😀 | 4 | 5 | 4 | f0 9f 98 80 |

Для Hello sizeof=6 и strlen=5: дополнительный элемент содержит NUL.

## Типы, массивы и wchar_t

```text
Hello
Hello
Hello
Hello
char=5 short=10 int=20 unsigned_long_long=40
Five elements, no NUL terminator: even a is not a C string here.

CHAR_BIT=8
int=4 long=4 long_long=8 bytes
uint8_t=1 bytes / 8 bits
uint16_t=2 bytes / 16 bits
uint32_t=4 bytes / 32 bits
uint64_t=8 bytes / 64 bits
uint_least32_t=4 bytes / 32 bits
uint_fast32_t=4 bytes / 32 bits

sizeof(wchar_t)=2
Hello: sizeof(array)=12 wcslen=5
Russian: sizeof(array)=14 wcslen=6
U+1F600: sizeof(array)=6 wcslen=2
wcslen counts wchar_t elements before NUL, not visible graphemes.
```

## Кодировки и Base64

```text
TEXT: Hello
UTF-8    : 48 65 6c 6c 6f | bytes: 5
UTF-32 LE: 48 00 00 00 65 00 00 00 6c 00 00 00 6c 00 00 00 6f 00 00 00 | bytes: 20
UTF-32 BE: 00 00 00 48 00 00 00 65 00 00 00 6c 00 00 00 6c 00 00 00 6f | bytes: 20

TEXT: Привет
UTF-8    : d0 9f d1 80 d0 b8 d0 b2 d0 b5 d1 82 | bytes: 12
UTF-32 LE: 1f 04 00 00 40 04 00 00 38 04 00 00 32 04 00 00 35 04 00 00 42 04 00 00 | bytes: 24
UTF-32 BE: 00 00 04 1f 00 00 04 40 00 00 04 38 00 00 04 32 00 00 04 35 00 00 04 42 | bytes: 24

TEXT: ёж
UTF-8    : d1 91 d0 b6 | bytes: 4
UTF-32 LE: 51 04 00 00 36 04 00 00 | bytes: 8
UTF-32 BE: 00 00 04 51 00 00 04 36 | bytes: 8

TEXT: 大学
UTF-8    : e5 a4 a7 e5 ad a6 | bytes: 6
UTF-32 LE: 27 59 00 00 66 5b 00 00 | bytes: 8
UTF-32 BE: 00 00 59 27 00 00 5b 66 | bytes: 8

TEXT: 😀
UTF-8    : f0 9f 98 80 | bytes: 4
UTF-32 LE: 00 f6 01 00 | bytes: 4
UTF-32 BE: 00 01 f6 00 | bytes: 4

Generic UTF-32: ff fe 00 00 27 59 00 00 66 5b 00 00
BOM: ff fe 00 00 order: little-endian
0xB8 as cp1251: ё
0xB8 as UTF-8: UnicodeDecodeError: 'utf-8' codec can't decode byte 0xb8 in position 0: invalid start byte
ё cp1251 b8
ё utf-8 d1 91
ё utf-32-le 51 04 00 00
Combining example: 'ё' code points: 2 UTF-8 bytes: 4

Text: 大学
UTF-8 bytes: e5 a4 a7 e5 ad a6
Base64: 5aSn5a2m
Decoded bytes: e5 a4 a7 e5 ad a6
Decoded text: 大学
Padding: b'' ->  length: 0
Padding: b'A' -> QQ== length: 4
Padding: b'AB' -> QUI= length: 4
Padding: b'ABC' -> QUJD length: 4
Padding: b'ABCD' -> QUJDRA== length: 8
Padding: b'ABCDE' -> QUJDREU= length: 8
Ordinary Base64: +//vAQI=
URL-safe Base64: -__vAQI=
Base64 is a reversible byte-to-text representation, not encryption.
```

## Гомоглифы и Unicode-идентификаторы

```text
М3О-304БВ-26 first three code points: U+041C U+0033 U+041E
M3O-304БВ-26 first three code points: U+004D U+0033 U+004F
Equal: False
Python Unicode identifiers: 304 7
Technical validity does not replace a team's naming convention.

C Unicode identifiers: student=304 Chinese_student=7
```

В entities.html буква ё, &#1105; и &#x451; дали один и тот же символ U+0451.

## Персональный генератор

ФИО латиницей: Daniil Korzhov Kirillovich. Маркер: `68971101051051083275111114122104111118327510511410510810811111810599104`. Длина 71.

100 000 случайных цифр + три маркера = 100213 байт. Позиции: [0, 50071, 100142]. stdout сохранён командой shell.

Исходный SHA-256: `5bc187f8ee045691ccaabff9b738202a992f358b1933ea8287efd37619de7353`.

## Поиск и удаление

| Степень | Значение | Неперекрывающиеся вхождения в исходном тексте |
|---:|---:|---:|
| 0 | 1 | 10139 |
| 1 | 2 | 10223 |
| 2 | 4 | 10049 |
| 3 | 8 | 9853 |
| 4 | 16 | 1023 |
| 5 | 32 | 1055 |
| 6 | 64 | 1051 |
| 7 | 128 | 122 |
| 8 | 256 | 104 |
| 9 | 512 | 115 |
| 10 | 1024 | 10 |
| 11 | 2048 | 20 |
| 12 | 4096 | 5 |
| 13 | 8192 | 9 |
| 14 | 16384 | 1 |
| 15 | 32768 | 1 |
| 16 | 65536 | 0 |
| 17 | 131072 | 0 |
| 18 | 262144 | 0 |
| 19 | 524288 | 0 |
| 20 | 1048576 | 0 |
| 21 | 2097152 | 0 |
| 22 | 4194304 | 0 |
| 23 | 8388608 | 0 |
| 24 | 16777216 | 0 |
| 25 | 33554432 | 0 |
| 26 | 67108864 | 0 |
| 27 | 134217728 | 0 |
| 28 | 268435456 | 0 |
| 29 | 536870912 | 0 |
| 30 | 1073741824 | 0 |
| 31 | 2147483648 | 0 |
| 32 | 4294967296 | 0 |
| 33 | 8589934592 | 0 |
| 34 | 17179869184 | 0 |
| 35 | 34359738368 | 0 |
| 36 | 68719476736 | 0 |
| 37 | 137438953472 | 0 |
| 38 | 274877906944 | 0 |
| 39 | 549755813888 | 0 |
| 40 | 1099511627776 | 0 |
| 41 | 2199023255552 | 0 |
| 42 | 4398046511104 | 0 |
| 43 | 8796093022208 | 0 |
| 44 | 17592186044416 | 0 |
| 45 | 35184372088832 | 0 |
| 46 | 70368744177664 | 0 |
| 47 | 140737488355328 | 0 |
| 48 | 281474976710656 | 0 |
| 49 | 562949953421312 | 0 |
| 50 | 1125899906842624 | 0 |
| 51 | 2251799813685248 | 0 |
| 52 | 4503599627370496 | 0 |
| 53 | 9007199254740992 | 0 |
| 54 | 18014398509481984 | 0 |
| 55 | 36028797018963968 | 0 |
| 56 | 72057594037927936 | 0 |
| 57 | 144115188075855872 | 0 |
| 58 | 288230376151711744 | 0 |
| 59 | 576460752303423488 | 0 |
| 60 | 1152921504606846976 | 0 |
| 61 | 2305843009213693952 | 0 |
| 62 | 4611686018427387904 | 0 |
| 63 | 9223372036854775808 | 0 |
| 64 | 18446744073709551616 | 0 |

Сумма независимых исходных подсчётов: 43780; разные шаблоны могут пересекаться.

Удаление re.sub выполнялось по убыванию степеней. Первый проход: 56545 байт. Два новых совпадения 65536, возникшие при склейке, удалены вторым проходом. Итог: 56535 байт; удалено 43678 байт и 39850 совпадений. Контрольный поиск всех 65 шаблонов пуст.

Итоговый SHA-256: `378abb0485a424da881a833955e8d3a530e0b841cc9bf698fbf8d378e3a731b3`.

Для 1024 удаление от короткого к длинному оставляет 0; от длинного к короткому — пустую строку. Для 111 шаблон 11 даёт 1 обычное и 2 перекрывающихся совпадения.

## Форма

49 проверок Node.js и 12 проверок в Chrome пройдены. Пустая форма, неверные алфавит, телефон, почта, календарная дата и порт отклоняются. Учебная regex-дата 2026-02-31 проходит форму шаблона, но не календарную проверку.

![Корректный пример](../evidence/form-valid.png)

![Ошибки полей](../evidence/form-invalid.png)

## URI и percent-encoding

```json
{
  "sample": "https://example.org:8443/api/v1/student-profile?id=304&group=%D0%9C3%D0%9E-304%D0%91%D0%92-26#results",
  "regex": {
    "protocol": "https:",
    "hostname": "example.org",
    "port": "8443",
    "pathname": "/api/v1/student-profile",
    "search": "?id=304&group=%D0%9C3%D0%9E-304%D0%91%D0%92-26",
    "hash": "#results"
  },
  "url": {
    "protocol": "https:",
    "hostname": "example.org",
    "port": "8443",
    "pathname": "/api/v1/student-profile",
    "search": "?id=304&group=%D0%9C3%D0%9E-304%D0%91%D0%92-26",
    "hash": "#results"
  },
  "query": {
    "id": "304",
    "group": "М3О-304БВ-26"
  },
  "percent": {
    "original": "М3О-304БВ-26",
    "encoded": "%D0%9C3%D0%9E-304%D0%91%D0%92-26",
    "decoded": "М3О-304БВ-26"
  },
  "limits": {
    "ipv6": "https://[::1]:8443/path",
    "regex": null,
    "url": {
      "protocol": "https:",
      "hostname": "[::1]",
      "port": "8443",
      "pathname": "/path",
      "search": "",
      "hash": ""
    }
  },
  "naming": [
    [
      "LK_employee",
      "employeeAccount",
      "camelCase; английский термин без русской аббревиатуры"
    ],
    [
      "user_kabinet",
      "userAccount",
      "единый английский язык и camelCase"
    ],
    [
      "Student_name",
      "studentName",
      "camelCase для переменной"
    ],
    [
      "lichnyKabinetEmployee",
      "employeeAccount",
      "понятный английский термин вместо транслита"
    ],
    [
      "/api/LK_employee/get-Dannye?user_Nomer=304",
      "/api/employee-accounts?userId=304",
      "kebab-case для ресурса, camelCase для параметров"
    ]
  ],
  "originalNamingURI": "https://server.example/LK_employee/get-Dannye?user_Nomer=304",
  "normalizedURI": "https://server.example/employee-accounts?userId=304"
}
```

## Вывод

Байты, кодовые точки, кодовые единицы и пользовательские графемы измеряют разные вещи. UTF-8/UTF-32 задают представление Unicode-текста, Base64 представляет произвольные байты текстом, HTML-ссылки адресуют кодовую точку, percent-encoding применяется к компонентам URI. Regex проверяет выбранные шаблоны; календарь и полноценный URL требуют проверки смысла и специализированного парсера.

Точные команды и ограничения приведены в README.md. Соответствие обязательным пунктам — CHECKLIST.md. Источник задания: VPD_03_2026.pdf.
