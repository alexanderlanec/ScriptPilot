"""Command-line interface for NightShift Canvas."""
import argparse
import textwrap
from typing import Iterable

class PromptBank:
    """Temporary container for prompt generation data."""

    def __init__(self) -> None:
        self._prompts = [
            "Sketch a mood inspired by a city skyline and retro synth waves.",
            "Imagine a bot that curates midnight playlists for writers.",
        ]

    def sample(self, count: int = 1) -> Iterable[str]:
        for prompt in self._prompts[:count]:
            yield prompt


def configure_parser(parser: argparse.ArgumentParser) -> None:
    parser.description = "NightShift Canvas CLI"
    parser.add_argument("--prompt", action="store_true", help="print a prompt pair")
    parser.add_argument("--story", action="store_true", help="talk through a mini scene idea")


def main(argv=None):
    parser = argparse.ArgumentParser()
    configure_parser(parser)
    args = parser.parse_args(argv)

    prompt_bank = PromptBank()
    if args.prompt or not any(vars(args).values()):
        for item in prompt_bank.sample():
            print(textwrap.fill(item, width=70))
    elif args.story:
        print("Story commands are still getting written — stay tuned.")


if __name__ == "__main__":
    main()
