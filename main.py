"""Missed the 9 AM call: best one-line excuse."""
from pathlib import Path
LINE = "Sorry I missed the 9 a.m. call — my neighbour knocked at 8:59 to ask if I could hear his smoke alarm, and by the time we found it was just his kettle, you'd all decided without me."
def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(LINE)
if __name__ == "__main__":
    main()
