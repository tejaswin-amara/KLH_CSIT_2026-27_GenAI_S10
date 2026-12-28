"""Week 4 Tokenizer Lab: Comparison of BPE, WordPiece, SentencePiece & Gemini API.

Compares pretrained subword tokenizers across English, Telugu, and Hindi text,
matching the Week 4 lab specification with optional live Gemini API token counting.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from typing import Any

TOKENIZERS: dict[str, str] = {
    "BPE - GPT-2": "gpt2",
    "WordPiece - Multilingual BERT": "bert-base-multilingual-cased",
    "SentencePiece - XLM-R": "xlm-roberta-base",
}

TEXTS: dict[str, str] = {
    "English": "Artificial intelligence is changing the world.",
    "Telugu": "కృత్రిమ మేధస్సు ప్రపంచాన్ని మారుస్తోంది.",
    "Hindi": "कृत्रिम बुद्धिमत्ता दुनिया को बदल रही है।",
}

DEFAULT_GEMINI_MODEL = "gemini-4-hydrogen"


@dataclass(frozen=True)
class TokenizerResult:
    """Immutable record for one (language, tokenizer) evaluation."""

    language: str
    tokenizer_name: str
    char_count: int
    word_count: int
    tokens: tuple[str, ...]
    token_ids: tuple[int, ...]
    token_count: int
    content_token_count: int | None
    overhead_tokens: int | None = None

    @property
    def tokens_per_word(self) -> float:
        return round(self.token_count / self.word_count, 2)

    @property
    def chars_per_token(self) -> float:
        return round(self.char_count / self.token_count, 2) if self.token_count else 0.0

    @property
    def content_tokens_per_word(self) -> float | None:
        if self.content_token_count is None:
            return None
        return round(self.content_token_count / self.word_count, 2)


def normalize_for_roundtrip(text: str) -> str:
    """Normalize whitespace around punctuation for cross-tokenizer round-trip checks."""
    collapsed = re.sub(r"\s+", " ", text.strip())
    return re.sub(r"\s+([.,!?;:।])", r"\1", collapsed)


def get_gemini_api_key() -> str | None:
    """Load GEMINI_API_KEY from Colab Secrets (if in Colab) or environment variables."""
    try:
        from google.colab import userdata  # type: ignore[import-not-found]

        secret = userdata.get("GEMINI_API_KEY")
        if secret:
            return secret
    except Exception:
        pass
    return os.environ.get("GEMINI_API_KEY") or None


def load_tokenizers(tokenizer_map: dict[str, str] | None = None) -> dict[str, Any]:
    """Load all Hugging Face pretrained tokenizers with noisy logs suppressed."""
    import transformers
    from transformers import AutoTokenizer

    transformers.logging.set_verbosity_error()
    selected = tokenizer_map or TOKENIZERS
    loaded: dict[str, Any] = {}
    for display_name, model_id in selected.items():
        print(f"Loading {display_name} ({model_id})...")
        loaded[display_name] = AutoTokenizer.from_pretrained(model_id)
    return loaded


def evaluate_hf_tokenizer(
    language: str,
    text: str,
    tokenizer_name: str,
    tokenizer: Any,
) -> TokenizerResult:
    """Encode text with and without special tokens and validate round-trip integrity."""
    encoded = tokenizer(text, add_special_tokens=True, truncation=False)
    token_ids = list(encoded["input_ids"])
    tokens = list(tokenizer.convert_ids_to_tokens(token_ids))
    no_special_ids = tokenizer(text, add_special_tokens=False, truncation=False)["input_ids"]

    if not token_ids or not tokens:
        raise ValueError(f"Empty token output for {tokenizer_name} on {language}")

    decoded = tokenizer.decode(token_ids, skip_special_tokens=True)
    if normalize_for_roundtrip(decoded) != normalize_for_roundtrip(text):
        raise AssertionError(
            f"Round-trip mismatch for {tokenizer_name} ({language}): "
            f"{decoded!r} != {text!r}"
        )

    return TokenizerResult(
        language=language,
        tokenizer_name=tokenizer_name,
        char_count=len(text),
        word_count=len(text.split()),
        tokens=tuple(tokens),
        token_ids=tuple(token_ids),
        token_count=len(token_ids),
        content_token_count=len(no_special_ids),
        overhead_tokens=len(token_ids) - len(no_special_ids),
    )


def evaluate_gemini_tokenizer(
    gemini_client: Any,
    model_name: str,
    texts: dict[str, str] | None = None,
) -> list[TokenizerResult]:
    """Count tokens via Gemini API and estimate fixed wrapper overhead using an empty probe."""
    selected_texts = texts or TEXTS
    label = f"Gemini API ({model_name})"

    # Probe empty input to measure fixed request/template framing overhead
    baseline_overhead = gemini_client.models.count_tokens(
        model=model_name,
        contents="",
    ).total_tokens

    results: list[TokenizerResult] = []
    for language, text in selected_texts.items():
        total_tokens = gemini_client.models.count_tokens(
            model=model_name,
            contents=text,
        ).total_tokens
        net_content = max(0, total_tokens - baseline_overhead)
        results.append(
            TokenizerResult(
                language=language,
                tokenizer_name=label,
                char_count=len(text),
                word_count=len(text.split()),
                tokens=("[NOT EXPOSED BY API]",),
                token_ids=(),
                token_count=total_tokens,
                content_token_count=net_content,
                overhead_tokens=baseline_overhead,
            )
        )
    return results


def compare_tokenizers(
    loaded_tokenizers: dict[str, Any],
    texts: dict[str, str] | None = None,
    gemini_client: Any | None = None,
    gemini_model: str = DEFAULT_GEMINI_MODEL,
) -> list[TokenizerResult]:
    """Run all configured tokenizers across languages and print lab-format output."""
    selected_texts = texts or TEXTS
    all_results: list[TokenizerResult] = []

    gemini_by_lang: dict[str, TokenizerResult] = {}
    if gemini_client is not None:
        for res in evaluate_gemini_tokenizer(gemini_client, gemini_model, selected_texts):
            gemini_by_lang[res.language] = res

    for language, text in selected_texts.items():
        print("\n" + "=" * 75)
        print(f"LANGUAGE: {language}")
        print(f"INPUT TEXT: {text}")
        print("=" * 75)

        for tokenizer_name, tokenizer in loaded_tokenizers.items():
            res = evaluate_hf_tokenizer(language, text, tokenizer_name, tokenizer)
            all_results.append(res)
            print(f"\n{res.tokenizer_name}")
            print("Tokens     :", list(res.tokens))
            print("Token IDs  :", list(res.token_ids))
            print("Token count:", res.token_count)

        if language in gemini_by_lang:
            g_res = gemini_by_lang[language]
            all_results.append(g_res)
            print(f"\n{g_res.tokenizer_name}")
            print(
                f"Token count: {g_res.token_count} total "
                f"(~{g_res.content_token_count} net content + "
                f"{g_res.overhead_tokens} API framing overhead; "
                "individual pieces are not exposed by the API)"
            )

    return all_results


def format_summary_table(results: list[TokenizerResult]) -> str:
    """Format an aligned plain-text comparison table without external dependencies."""
    headers = (
        "Language",
        "Tokenizer",
        "Chars",
        "Words",
        "Total",
        "Content",
        "Overhead",
        "Tok/Word",
        "Char/Tok",
    )
    rows = [
        (
            r.language,
            r.tokenizer_name,
            str(r.char_count),
            str(r.word_count),
            str(r.token_count),
            str(r.content_token_count) if r.content_token_count is not None else "N/A",
            str(r.overhead_tokens) if r.overhead_tokens is not None else "N/A",
            f"{r.tokens_per_word:.2f}",
            f"{r.chars_per_token:.2f}",
        )
        for r in results
    ]

    widths = [
        max(len(h), *(len(row[i]) for row in rows))
        for i, h in enumerate(headers)
    ]
    fmt = "  ".join(f"{{:<{w}}}" if i < 2 else f"{{:>{w}}}" for i, w in enumerate(widths))
    sep = "  ".join("-" * w for w in widths)
    lines = [fmt.format(*headers), sep, *(fmt.format(*row) for row in rows)]
    return "\n".join(lines)


def main() -> None:
    loaded = load_tokenizers()

    gemini_client = None
    gemini_model = os.environ.get("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)
    api_key = get_gemini_api_key()
    if api_key:
        try:
            from google import genai

            gemini_client = genai.Client(api_key=api_key)
        except Exception as exc:
            print(f"Skipping Gemini API comparison (client init failed: {exc})")
    else:
        print("GEMINI_API_KEY not set — running Hugging Face tokenizers only.")

    results = compare_tokenizers(
        loaded,
        TEXTS,
        gemini_client=gemini_client,
        gemini_model=gemini_model,
    )
    print("\n" + "=" * 75)
    print("SUMMARY TABLE")
    print("=" * 75)
    print(format_summary_table(results))


if __name__ == "__main__":
    main()
