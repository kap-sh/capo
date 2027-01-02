"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#Chipset``."""

from typing import Literal, TypeAlias, cast

Chipset: TypeAlias = Literal[
    "GRAVITON",
    "INTEL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Chipset) -> str:
    return value


def _deserialize_json(data: str) -> Chipset:
    return cast(Chipset, data)
