# Соответствие 19 обязательным пунктам


Контрольный запуск: Windows x64, 15.12.2026. Все пункты проверены.


1. **Выполнено: ASCII: sizeof, strlen, dec/hex.** `strings/ascii.c`; `evidence/ascii.txt`

2. **Выполнено: Five UTF-8 strings and bytes.** `strings/utf8.c`; `evidence/encoding.json`

3. **Выполнено: ASCII in four array types.** `strings/arrays.c`; `evidence/arrays.txt`

4. **Выполнено: stdint, least, fast, CHAR_BIT.** `strings/types.c`; `evidence/types.txt`

5. **Выполнено: wchar_t and wcslen.** `strings/wide.c`; `evidence/wide.txt`

6. **Выполнено: UTF-32 LE/BE and BOM.** `strings/encoding.py`; `evidence/encoding.json`

7. **Выполнено: Byte 0xB8 and yo.** `strings/encoding.py`; `evidence/encoding.txt`

8. **Выполнено: Base64 roundtrip, padding, URL-safe.** `strings/base64_demo.py`; `evidence/base64.json`

9. **Выполнено: Cyrillic/Latin homoglyphs.** `strings/unicode_demo.py`; `evidence/unicode.json`

10. **Выполнено: Unicode identifiers in C and Python.** `strings/unicode_identifiers.c`; `strings/unicode_demo.py`; `evidence/c-unicode-status.json`

11. **Выполнено: HTML numeric references.** `strings/entities.html`

12. **Выполнено: 100000 random digits and three personal markers.** `regex/generator.c`; `evidence/regex.json`

13. **Выполнено: Generator stdout shell redirection.** `regex/VPD_Lab3.txt`; `evidence/generator-command.txt`

14. **Выполнено: 65 counts with re.findall.** `regex/regex.py`; `evidence/powers.csv`

15. **Выполнено: Descending deletion with re.sub.** `regex/regex.py`; `regex/VPD_Lab3_final.txt`

16. **Выполнено: HTML form and validation.** `web/index.html`; `web/validation.js`; `evidence/validation-tests.json`

17. **Выполнено: Regex and URL parser.** `web/uri_demo.js`; `evidence/uri.json`

18. **Выполнено: Percent-encoding and decoding.** `web/validation.js`; `evidence/uri.json`

19. **Выполнено: Consistent naming and normalized URI.** `web/uri_demo.js`; `evidence/uri.json`


Браузер: 12 успешных проверок, `evidence/browser-checks.json`. Валидация: 49 проверок Node.js.
