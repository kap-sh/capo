"""Generated from Smithy shape ``com.amazonaws.devopsguru#ResourceCollectionType``."""

from typing import Literal, TypeAlias

ResourceCollectionType: TypeAlias = Literal[
    "AWS_CLOUD_FORMATION",
    "AWS_SERVICE",
    "AWS_TAGS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceCollectionType) -> str:
    return value
