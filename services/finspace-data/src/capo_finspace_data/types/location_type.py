"""Generated from Smithy shape ``com.amazonaws.finspacedata#locationType``."""

from typing import Literal, TypeAlias

locationType: TypeAlias = Literal[
    "INGESTION",
    "SAGEMAKER",
]


# --- restJson1 ser/de ---
def serialize_json(value: locationType) -> str:
    return value
