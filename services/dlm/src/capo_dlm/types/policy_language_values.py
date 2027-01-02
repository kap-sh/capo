"""Generated from Smithy shape ``com.amazonaws.dlm#PolicyLanguageValues``."""

from typing import Literal, TypeAlias, cast

PolicyLanguageValues: TypeAlias = Literal[
    "SIMPLIFIED",
    "STANDARD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyLanguageValues) -> str:
    return value


def _deserialize_json(data: str) -> PolicyLanguageValues:
    return cast(PolicyLanguageValues, data)
