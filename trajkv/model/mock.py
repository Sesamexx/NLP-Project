"""Dependency-free integration fixture. This is not a language model."""

from ..cache.reference import fake_prefill
from ..contracts import Generation


class MockEngine:
    def __init__(self, page_size, max_words):
        self.page_size = page_size
        self.max_words = max_words

    def prefill(self, doc):
        source = fake_prefill(doc)
        self.prefix = source.prefix_length
        self.texts = doc.page_texts
        return source

    def generate(self, cache, prompt):
        # Recover page IDs from the gathered stream, never from labels or selector state.
        positions = cache.past_key_values[0][self.prefix:]
        pages = dict.fromkeys((pos - self.prefix) // self.page_size for _, pos in positions)
        query = set(prompt.turn.question.lower().split())
        best, answer = 0, "unknown"
        for page in pages:
            text = self.texts[page]
            score = len(query.intersection(text.lower().split()))
            if score > best:
                best, answer = score, text
        return Generation(" ".join(answer.split()[: self.max_words]), None, None)
