import json
from pathlib import Path

SAMPLES = ["Hello", "Привет", "ёж", "大学", "😀"]


def main():
    rows = []
    for text in SAMPLES:
        utf8 = text.encode("utf-8")
        le = text.encode("utf-32-le")
        be = text.encode("utf-32-be")
        assert le.decode("utf-32-le") == text
        assert be.decode("utf-32-be") == text
        row = dict(text=text, code_points=len(text), utf8_bytes=len(utf8),
                   c_array_bytes=len(utf8) + 1, utf8_hex=utf8.hex(" "),
                   utf32le_bytes=len(le), utf32le_hex=le.hex(" "),
                   utf32be_bytes=len(be), utf32be_hex=be.hex(" "))
        rows.append(row)
        print("TEXT:", text)
        print("UTF-8    :", utf8.hex(" "), "| bytes:", len(utf8))
        print("UTF-32 LE:", le.hex(" "), "| bytes:", len(le))
        print("UTF-32 BE:", be.hex(" "), "| bytes:", len(be))
        print()

    generic = "大学".encode("utf-32")
    if generic.startswith(bytes.fromhex("ff fe 00 00")):
        bom, order = "ff fe 00 00", "little-endian"
    elif generic.startswith(bytes.fromhex("00 00 fe ff")):
        bom, order = "00 00 fe ff", "big-endian"
    else:
        raise AssertionError("Expected a UTF-32 BOM from Python's utf-32 encoder")
    print("Generic UTF-32:", generic.hex(" "))
    print("BOM:", bom, "order:", order)
    assert generic.decode("utf-32") == "大学"

    data = bytes([0xB8])
    print("0xB8 as cp1251:", data.decode("cp1251"))
    try:
        data.decode("utf-8")
    except UnicodeDecodeError as error:
        error_text = str(error)
        print("0xB8 as UTF-8: UnicodeDecodeError:", error_text)
    else:
        raise AssertionError("A standalone 0xB8 must fail strict UTF-8 decoding")
    yo = {name: "ё".encode(name).hex(" ") for name in ("cp1251", "utf-8", "utf-32-le")}
    for name, value in yo.items():
        print("ё", name, value)

    # Optional illustration: two code points can form one displayed letter.
    combined = "е\u0308"
    print("Combining example:", repr(combined), "code points:", len(combined),
          "UTF-8 bytes:", len(combined.encode("utf-8")))
    out = Path(__file__).resolve().parents[1] / "evidence"
    out.mkdir(exist_ok=True)
    (out / "encoding.json").write_text(json.dumps(dict(samples=rows,
        utf32=dict(hex=generic.hex(" "), bom=bom, order=order),
        byte_b8_error=error_text, yo=yo), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
