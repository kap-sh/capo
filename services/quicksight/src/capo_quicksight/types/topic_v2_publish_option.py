"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicV2PublishOption``."""

from typing import Literal, TypeAlias

TopicV2PublishOption: TypeAlias = Literal[
    "DRAFT",
    "PUBLISH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TopicV2PublishOption) -> str:
    return value
