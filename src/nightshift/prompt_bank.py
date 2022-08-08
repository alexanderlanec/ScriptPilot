"""Small library to keep NightShift prompts."""
from typing import Iterable, List

PROMPT_SET: List[str] = [
    "Sketch a mood inspired by a city skyline and retro synth waves.",
    "Imagine a bot that curates midnight playlists for writers.",
    "Blend a calm web2 planning whiteboard with a tiny web3 collectible idea.",
]

class PromptBank:
    """Manage prompt snippets and offer quick grabs."""

    def __init__(self) -> None:
        self._prompts = PROMPT_SET

    def sample(self, count: int = 1) -> Iterable[str]:
        return self._prompts[:count]
