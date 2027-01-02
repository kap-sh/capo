"""Generated from Smithy shape ``com.amazonaws.connect#AfterContactWorkHandling``."""

from typing import Literal, TypeAlias, cast

AfterContactWorkHandling: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AfterContactWorkHandling) -> str:
    return value


def _deserialize_json(data: str) -> AfterContactWorkHandling:
    return cast(AfterContactWorkHandling, data)
