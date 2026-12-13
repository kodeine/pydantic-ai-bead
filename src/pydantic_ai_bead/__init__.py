"""Pydantic AI Harness sandbox integration for bead."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

from e2b import E2B
from pydantic_ai_harness.e2b_sandbox import E2BSandbox

BEAD_DOMAIN = "bead.run"
BEAD_API_URL = "https://api.bead.run"


@dataclass(kw_only=True)
class BeadSandbox(E2BSandbox[Any]):
    """Supply a bead sandbox as a Pydantic AI workspace."""

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.client is None:
            api_key = os.environ.get("BEAD_API_KEY")
            if not api_key:
                raise RuntimeError("BEAD_API_KEY must be set to use BeadSandbox")
            self.client = E2B(api_key=api_key, domain=BEAD_DOMAIN, api_url=BEAD_API_URL, debug=False)


__all__ = ["BEAD_API_URL", "BEAD_DOMAIN", "BeadSandbox"]
