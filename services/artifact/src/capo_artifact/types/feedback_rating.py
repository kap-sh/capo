"""Generated from Smithy shape ``com.amazonaws.artifact#FeedbackRating``."""

from typing import Literal, TypeAlias

FeedbackRating: TypeAlias = Literal[
    "THUMBS_UP",
    "THUMBS_DOWN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FeedbackRating) -> str:
    return value
