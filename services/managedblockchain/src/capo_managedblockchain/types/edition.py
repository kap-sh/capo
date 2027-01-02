"""Generated from Smithy shape ``com.amazonaws.managedblockchain#Edition``."""

from typing import Literal, TypeAlias, cast

Edition: TypeAlias = Literal[
    "STARTER",
    "STANDARD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Edition) -> str:
    return value


def _deserialize_json(data: str) -> Edition:
    return cast(Edition, data)
