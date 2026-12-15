import json
from pathlib import Path


def main():
    cyrillic = "М3О-304БВ-26"
    mixed = "M3O-304БВ-26"
    details = []
    for value in (cyrillic, mixed):
        codes = [f"U+{ord(char):04X}" for char in value[:3]]
        print(value, "first three code points:", " ".join(codes))
        details.append(dict(text=value, codes=codes))
    assert cyrillic != mixed
    print("Equal:", cyrillic == mixed)
    студент = 304
    学生 = 7
    assert студент == 304 and 学生 == 7
    print("Python Unicode identifiers:", студент, 学生)
    print("Technical validity does not replace a team's naming convention.")
    out = Path(__file__).resolve().parents[1] / "evidence"
    out.mkdir(exist_ok=True)
    (out / "unicode.json").write_text(json.dumps(dict(groups=details, equal=False,
        python_identifiers=True), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
