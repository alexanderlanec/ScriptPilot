"""Small library to keep NightShift prompts."""
import json
from pathlib import Path
from typing import Iterable, List, Optional

PROMPT_SET: List[str] = [
    "Sketch a mood inspired by a city skyline and retro synth waves.",
    "Imagine a bot that curates midnight playlists for writers.",
    "Blend a calm web2 planning whiteboard with a tiny web3 collectible idea.",
]
ASSET_PATH = Path(__file__).resolve().parent.parent / "assets" / "prompts.json"

class PromptBank:
    """Manage prompt snippets and offer quick grabs."""

    def __init__(self, data_file: Optional[Path] = None) -> None:
        self._source = Path(data_file) if data_file else ASSET_PATH
        self._prompts = self._load_prompts()

    def _load_prompts(self) -> List[str]:
        if self._source.exists():
            try:
                payload = json.loads(self._source.read_text())
                return [entry.get("text", "") for entry in payload if entry.get("text")]
            except json.JSONDecodeError:
                pass
        return PROMPT_SET

    def sample(self, count: int = 1) -> Iterable[str]:
        return self._prompts[:count]
