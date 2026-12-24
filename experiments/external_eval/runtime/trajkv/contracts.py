"""Public types. Importing this module must never load a model or tokenizer."""

from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any, Protocol


@dataclass(frozen=True)
class Document:
    doc_id: str
    token_ids: tuple[int, ...]
    page_texts: tuple[str, ...]


@dataclass(frozen=True)
class Turn:
    turn_id: int
    question: str
    title: str | None = None


@dataclass(frozen=True)
class Labels:
    references: tuple[str, ...] = ()
    gold_spans: tuple[tuple[int, int], ...] | None = None


@dataclass(frozen=True)
class Episode:
    document: Document
    turns: tuple[Turn, ...]
    labels: dict[int, Labels]


@dataclass(frozen=True)
class TurnView:
    turn: Turn
    history: tuple[tuple[str, str], ...]
    hot_pages: tuple[int, ...]


@dataclass(frozen=True)
class Selection:
    page_ids: tuple[int, ...]
    page_scores: tuple[float, ...] | None = None


@dataclass(frozen=True)
class PageLayout:
    length: int
    page_size: int
    pin_first: bool = True

    @property
    def n_pages(self):
        return (self.length + self.page_size - 1) // self.page_size

    @property
    def fixed(self):
        last = self.n_pages - 1
        return frozenset((0, last) if self.pin_first else (last,))

    def __post_init__(self):
        if self.length <= 0 or self.page_size <= 0:
            raise ValueError("Document and page lengths must be positive")


@dataclass
class PrefillResult:
    source: Any
    prefix_length: int
    length: int


@dataclass
class CacheView:
    past_key_values: Any
    next_position: int
    physical_length: int
    h2d_bytes: int | None = None


@dataclass(frozen=True)
class Prompt:
    turn: Turn
    history: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Generation:
    answer: str
    generated_tokens: int | None
    first_token_ms: float | None


class Dataset(Protocol):
    def episodes(self) -> Iterable[Episode]: ...


class Selector(Protocol):
    def reset(self, doc: Document, layout: PageLayout) -> None: ...
    def select(self, view: TurnView, budget: int) -> Selection: ...


class Backend(Protocol):
    def load(self, source: PrefillResult, layout: PageLayout) -> None: ...
    def materialize(self, page_ids: tuple[int, ...]) -> CacheView: ...
    def close(self) -> None: ...


class Engine(Protocol):
    def prefill(self, doc: Document) -> PrefillResult: ...
    def generate(self, cache: CacheView, prompt: Prompt) -> Generation: ...
