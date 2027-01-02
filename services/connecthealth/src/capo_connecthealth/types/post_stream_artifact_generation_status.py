"""Generated from Smithy shape ``com.amazonaws.connecthealth#PostStreamArtifactGenerationStatus``."""

from typing import Literal, TypeAlias, cast

PostStreamArtifactGenerationStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "FAILED",
    "COMPLETED",
    "PENDING",
    "SKIPPED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PostStreamArtifactGenerationStatus:
    return cast(PostStreamArtifactGenerationStatus, data)
