"""Generated from Smithy shape ``com.amazonaws.medialive#TtmlDestinationStyleControl``."""

from typing import Literal, TypeAlias, cast

"""Ttml Destination Style Control"""
TtmlDestinationStyleControl: TypeAlias = Literal[
    "PASSTHROUGH",
    "USE_CONFIGURED",
    "MANUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TtmlDestinationStyleControl) -> str:
    return value


def _deserialize_json(data: str) -> TtmlDestinationStyleControl:
    return cast(TtmlDestinationStyleControl, data)
