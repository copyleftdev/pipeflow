from __future__ import annotations

from typing import Any

from .pipeline import Pipeline, Source


def load_config(config: dict[str, Any]) -> Pipeline:
    """Build a Pipeline from a config dict.

    A config may declare a list of ``sources``; each source has a ``name`` and
    an optional list of ``records``.
    """
    sources = [
        Source(name=spec["name"], records=list(spec.get("records", [])))
        for spec in config["sources"]
    ]
    return Pipeline(sources=sources)
