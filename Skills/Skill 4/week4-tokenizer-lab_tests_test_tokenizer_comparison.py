"""Unit tests for tokenizer_comparison.py using lightweight deterministic fakes."""

from __future__ import annotations

import unittest
from types import SimpleNamespace

from tokenizer_comparison import (
    TEXTS,
    compare_tokenizers,
    evaluate_gemini_tokenizer,
    evaluate_hf_tokenizer,
    format_summary_table,
    normalize_for_roundtrip,
)


class FakeHFTokenizer:
    """Minimal mock mimicking Hugging Face tokenizer behavior for offline testing."""

    def __init__(self, add_wrappers: bool = True) -> None:
        self.add_wrappers = add_wrappers

    def __call__(self, text: str, add_special_tokens: bool = True, truncation: bool = False):
        words = text.split()
        ids = list(range(10, 10 + len(words)))
        if add_special_tokens and self.add_wrappers:
            ids = [101] + ids + [102]
        self._last_map = {10 + i: w for i, w in enumerate(words)}
        return {"input_ids": ids}

    def convert_ids_to_tokens(self, ids: list[int]) -> list[str]:
        tokens = []
        for idx in ids:
            if idx == 101:
                tokens.append("[CLS]")
            elif idx == 102:
                tokens.append("[SEP]")
            else:
                tokens.append(self._last_map[idx])
        return tokens

    def decode(self, ids: list[int], skip_special_tokens: bool = True) -> str:
        kept = [self._last_map[i] for i in ids if i not in (101, 102)]
        return " ".join(kept)


class FakeGeminiModels:
    def __init__(self, overhead: int = 33) -> None:
        self.overhead = overhead

    def count_tokens(self, model: str, contents: str):
        content_len = 0 if not contents else len(contents.split()) + 2
        return SimpleNamespace(total_tokens=self.overhead + content_len)


class TestTokenizerComparison(unittest.TestCase):
    def test_normalize_for_roundtrip_handles_indic_and_english_punctuation(self) -> None:
        self.assertEqual(
            normalize_for_roundtrip("Artificial intelligence is changing the world . "),
            "Artificial intelligence is changing the world.",
        )
        self.assertEqual(
            normalize_for_roundtrip("कृत्रिम बुद्धिमत्ता दुनिया को बदल रही है ।"),
            "कृत्रिम बुद्धिमत्ता दुनिया को बदल रही है।",
        )

    def test_evaluate_hf_tokenizer_counts_and_overhead(self) -> None:
        tok = FakeHFTokenizer(add_wrappers=True)
        for lang, text in TEXTS.items():
            res = evaluate_hf_tokenizer(lang, text, "Fake - WordPiece", tok)
            expected_words = len(text.split())
            self.assertEqual(res.content_token_count, expected_words)
            self.assertEqual(res.token_count, expected_words + 2)
            self.assertEqual(res.overhead_tokens, 2)

    def test_evaluate_gemini_tokenizer_separates_framing_overhead(self) -> None:
        fake_client = SimpleNamespace(models=FakeGeminiModels(overhead=33))
        results = evaluate_gemini_tokenizer(fake_client, "gemini-4-hydrogen", TEXTS)
        self.assertEqual(len(results), 3)
        for res in results:
            self.assertEqual(res.tokens, ("[NOT EXPOSED BY API]",))
            self.assertEqual(res.overhead_tokens, 33)
            self.assertEqual(res.token_count, res.content_token_count + 33)

    def test_compare_tokenizers_and_summary_table(self) -> None:
        loaded = {"Fake - BPE": FakeHFTokenizer(add_wrappers=False)}
        fake_client = SimpleNamespace(models=FakeGeminiModels(overhead=33))
        results = compare_tokenizers(loaded, TEXTS, gemini_client=fake_client)
        self.assertEqual(len(results), 6)
        table = format_summary_table(results)
        self.assertIn("English", table)
        self.assertIn("Telugu", table)
        self.assertIn("Hindi", table)
        self.assertIn("Gemini API (gemini-4-hydrogen)", table)


if __name__ == "__main__":
    unittest.main()
