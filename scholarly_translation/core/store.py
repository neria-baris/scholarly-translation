"""Deterministic IDs for source records."""
from __future__ import annotations

import hashlib


def deterministic_id(*parts: str) -> str:
    """Stable ID derived from source identity/version/page/segment identity.

    Parts are length-prefixed before joining so that no combination of
    part boundaries can collide (e.g. ("a|b", "c") vs ("a", "b|c")).
    """
    canonical = "".join(f"{len(str(p))}:{p}|" for p in parts)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]
    return digest
