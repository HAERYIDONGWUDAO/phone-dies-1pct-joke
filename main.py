from pathlib import Path
ENTRY = 'At 1%, my phone becomes an honest friend: it shows me exactly who I would text if I had ten seconds and no dignity left.'
LIMIT = 200
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
if __name__ == "__main__":
    assert "\n" not in ENTRY.strip() and len(ENTRY) <= 199
    assert "1%" in ENTRY
    main()
