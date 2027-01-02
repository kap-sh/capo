"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicFilterOperator``."""

from typing import Literal, TypeAlias

TopicFilterOperator: TypeAlias = Literal[
    "StringEquals",
    "StringLike",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TopicFilterOperator) -> str:
    return value
