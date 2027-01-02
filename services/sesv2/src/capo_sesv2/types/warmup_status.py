"""Generated from Smithy shape ``com.amazonaws.sesv2#WarmupStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The warmup status of a dedicated IP.</p>"""
WarmupStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "DONE",
    "NOT_APPLICABLE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> WarmupStatus:
    return cast(WarmupStatus, data)
