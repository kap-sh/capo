"""Generated from Smithy shape ``com.amazonaws.sagemakera2iruntime#ContentClassifier``."""

from typing import Literal, TypeAlias

ContentClassifier: TypeAlias = Literal[
    "FreeOfPersonallyIdentifiableInformation",
    "FreeOfAdultContent",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContentClassifier) -> str:
    return value
