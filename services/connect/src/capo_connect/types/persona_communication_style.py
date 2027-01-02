"""Generated from Smithy shape ``com.amazonaws.connect#PersonaCommunicationStyle``."""

from typing import Literal, TypeAlias, cast

PersonaCommunicationStyle: TypeAlias = Literal[
    "STANDARD",
    "VERBOSE",
    "CONCISE",
    "TERSE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PersonaCommunicationStyle) -> str:
    return value


def _deserialize_json(data: str) -> PersonaCommunicationStyle:
    return cast(PersonaCommunicationStyle, data)
