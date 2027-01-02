"""Generated from Smithy shape ``com.amazonaws.apiportal#PreviewStatus``."""

from typing import Literal, TypeAlias, cast

PreviewStatus: TypeAlias = Literal[
    "PREVIEW_IN_PROGRESS",
    "PREVIEW_FAILED",
    "PREVIEW_READY",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PreviewStatus:
    return cast(PreviewStatus, data)
