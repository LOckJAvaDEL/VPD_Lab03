import base64
import json
from pathlib import Path


def main():
    text = "大学"
    raw = text.encode("utf-8")
    encoded = base64.b64encode(raw)
    restored = base64.b64decode(encoded, validate=True)
    assert restored == raw
    assert restored.decode("utf-8") == text
    print("Text:", text)
    print("UTF-8 bytes:", raw.hex(" "))
    print("Base64:", encoded.decode("ascii"))
    print("Decoded bytes:", restored.hex(" "))
    print("Decoded text:", restored.decode("utf-8"))
    padding = []
    for value in (b"", b"A", b"AB", b"ABC", b"ABCD", b"ABCDE"):
        result = base64.b64encode(value).decode("ascii")
        expected = 4 * ((len(value) + 2) // 3)
        assert len(result) == expected
        assert base64.b64decode(result, validate=True) == value
        padding.append(dict(bytes=len(value), base64=result, length=len(result),
                            padding=result.count("=")))
        print("Padding:", repr(value), "->", result, "length:", len(result))
    sample = bytes([251, 255, 239, 1, 2])
    normal = base64.b64encode(sample).decode("ascii")
    urlsafe = base64.urlsafe_b64encode(sample).decode("ascii")
    assert base64.urlsafe_b64decode(urlsafe) == sample
    print("Ordinary Base64:", normal)
    print("URL-safe Base64:", urlsafe)
    print("Base64 is a reversible byte-to-text representation, not encryption.")
    out = Path(__file__).resolve().parents[1] / "evidence"
    out.mkdir(exist_ok=True)
    (out / "base64.json").write_text(json.dumps(dict(text=text, utf8_hex=raw.hex(" "),
        original_bytes=len(raw), encoded_bytes=len(encoded), base64=encoded.decode("ascii"),
        restored_text=restored.decode("utf-8"), padding=padding,
        urlsafe=dict(raw_hex=sample.hex(" "), normal=normal, urlsafe=urlsafe)),
        ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
