"""Generated from Smithy shape ``com.amazonaws.cloudextensions#UpdateStrategy``."""

from typing import Literal, TypeAlias, cast

"""Controls how a profile entry tracks new extension releases."""
UpdateStrategy: TypeAlias = Literal[
    "AUTOMATIC",
    "MANUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateStrategy) -> str:
    return value


def _deserialize_json(data: str) -> UpdateStrategy:
    return cast(UpdateStrategy, data)
