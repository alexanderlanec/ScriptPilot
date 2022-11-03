"""Quick preview tool for prompt assets."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "assets" / "prompts.json"


def main() -> None:
    content = DATA_FILE.read_text()
    prompts = json.loads(content)
    for item in prompts:
        print(item.get("text", ""))


if __name__ == "__main__":
    main()
