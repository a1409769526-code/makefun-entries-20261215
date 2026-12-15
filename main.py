"""One-line real pain: deploying on a Friday."""
from pathlib import Path
LINE = "Deploying on Friday is just scheduling your weekend with the on-call phone as the third wheel."
def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(LINE)
if __name__ == "__main__":
    main()
