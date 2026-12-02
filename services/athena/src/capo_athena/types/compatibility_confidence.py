"""Generated from Smithy shape ``com.amazonaws.athena#CompatibilityConfidence``."""

from typing import Literal, TypeAlias, cast

CompatibilityConfidence: TypeAlias = Literal[
    "NO_TRANSLATION_NEEDED",
    "TRANSLATED_TO_TARGET_DIALECT",
    "TRANSLATION_NEEDS_HUMAN_REVIEW",
]


# --- restJson1 ser/de ---
def serialize_json(value: CompatibilityConfidence) -> str:
    return value


def deserialize_json(data: str) -> CompatibilityConfidence:
    return cast(CompatibilityConfidence, data)
