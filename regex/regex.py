import csv
import json
from pathlib import Path
import re

PERSON = "Daniil Korzhov Kirillovich"
RANDOM_DIGITS = 100000


def remove_descending(text, powers):
    # A shorter deletion can join digits and create a new longer match.
    # Repeat descending passes only when needed; each successful pass shortens the text.
    result = text
    passes = []
    while True:
        counts = []
        for value in reversed(powers):
            pattern = re.escape(value)
            count = len(re.findall(pattern, result))
            result = re.sub(pattern, "", result)
            counts.append(dict(value=value, count=count))
        removed = sum(row["count"] for row in counts)
        if removed == 0:
            break
        passes.append(dict(number=len(passes) + 1, length=len(result),
                           removed_matches=removed, counts=counts))
    return result, passes


def main():
    folder = Path(__file__).resolve().parent
    root = folder.parent
    raw = (folder / "VPD_Lab3.txt").read_bytes()
    text = raw.decode("ascii")
    assert re.fullmatch(r"[0-9]+", text), "Only digits; no spaces or line endings"
    control = "".join(str(byte) for byte in PERSON.encode("ascii"))
    positions = [match.start() for match in re.finditer(re.escape(control), text)]
    expected = [0, len(control) + RANDOM_DIGITS // 2, 2 * len(control) + RANDOM_DIGITS]
    assert positions == expected, (positions, expected)
    assert len(raw) == RANDOM_DIGITS + 3 * len(control)
    assert text.startswith(control) and text.endswith(control)

    powers = [str(2 ** exponent) for exponent in range(65)]
    counts = [dict(exponent=exponent, value=value,
                   count=len(re.findall(re.escape(value), text)))
              for exponent, value in enumerate(powers)]
    result, passes = remove_descending(text, powers)
    assert not any(re.search(re.escape(value), result) for value in powers)
    assert len(text) - len(result) == sum(
        len(row["value"]) * row["count"] for one_pass in passes for row in one_pass["counts"])
    (folder / "VPD_Lab3_final.txt").write_bytes(result.encode("ascii"))
    assert re.sub("1", "", "1024") == "024"
    order_demo = {}
    for label, sequence in (("ascending", powers), ("descending", reversed(powers))):
        value = "1024"
        for power in sequence:
            value = re.sub(re.escape(power), "", value)
        order_demo[label] = value
    sample = "111"
    ordinary = len(re.findall("11", sample))
    overlapping = len(re.findall(r"(?=(11))", sample))
    random_overlap = dict(pattern="11", normal=len(re.findall("11", text)),
                          overlapping=len(re.findall(r"(?=(11))", text)))
    assert (ordinary, overlapping) == (1, 2)
    assert remove_descending("651536", powers)[0] == ""

    evidence = root / "evidence"
    evidence.mkdir(exist_ok=True)
    with (evidence / "powers.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["exponent", "value", "count"])
        writer.writeheader()
        writer.writerows(counts)
    report = dict(person=PERSON, seed=10, random_digits=RANDOM_DIGITS, control=control,
        control_length=len(control), marker_count=len(positions), marker_positions=positions,
        original_bytes=len(raw), final_bytes=len(result), removed_bytes=len(text) - len(result),
        sum_original_pattern_counts=sum(row["count"] for row in counts),
        actual_removed_matches=sum(p["removed_matches"] for p in passes),
        passes=passes, powers=counts, order_example=order_demo,
        overlap_example=dict(text=sample, pattern="11", normal=ordinary, overlapping=overlapping),
        random_overlap=random_overlap,
        regex_examples=dict(greedy=re.findall(r"<.*>", "<b>A</b><i>B</i>"),
                            lazy=re.findall(r"<.*?>", "<b>A</b><i>B</i>"),
                            escaped=re.findall(re.escape("a+b"), "a+b aaab")))
    (evidence / "regex.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Person:", PERSON)
    print("Control:", control)
    print("Marker positions:", positions)
    print("Original bytes:", len(raw), "final bytes:", len(result))
    print("Sum of original counts per pattern:", report["sum_original_pattern_counts"])
    print("Actual removed matches:", report["actual_removed_matches"], "passes:", len(passes))
    print("Original counts can overlap BETWEEN patterns; do not treat their sum as deleted bytes.")
    for row in counts:
        print(f"2^{row['exponent']:2} = {row['value']:>20} : {row['count']}")
    print("Deletion order example:", order_demo)
    print("Overlap example:", report["overlap_example"])
    print("No power-of-two patterns remain:", not any(re.search(re.escape(v), result) for v in powers))


if __name__ == "__main__":
    main()
