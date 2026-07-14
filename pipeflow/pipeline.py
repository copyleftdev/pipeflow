from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterator


@dataclass
class Source:
    """A named data source that yields records."""

    name: str
    records: list[dict[str, Any]] = field(default_factory=list)

    def read(self) -> Iterator[dict[str, Any]]:
        yield from self.records


@dataclass
class Pipeline:
    """An ordered set of sources. A pipeline with no sources is a no-op."""

    sources: list[Source] = field(default_factory=list)

    @property
    def is_noop(self) -> bool:
        return not self.sources

    def run(self) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        for source in self.sources:
            out.extend(source.read())
        return out
