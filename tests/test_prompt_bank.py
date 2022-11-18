"""Basic checks for prompt assets."""
from pathlib import Path

from nightshift.prompt_bank import PromptBank


def test_prompt_bank_reads_data(tmp_path):
    fake_file = tmp_path / "prompts.json"
    fake_file.write_text('[{"text": "Track a calm hangout session."]')
    bank = PromptBank(data_file=fake_file)
    assert list(bank.sample(1))
