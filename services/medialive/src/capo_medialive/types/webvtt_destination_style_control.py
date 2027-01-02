"""Generated from Smithy shape ``com.amazonaws.medialive#WebvttDestinationStyleControl``."""

from typing import Literal, TypeAlias, cast

"""Webvtt Destination Style Control"""
WebvttDestinationStyleControl: TypeAlias = Literal[
    "NO_STYLE_DATA",
    "PASSTHROUGH",
    "MANUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WebvttDestinationStyleControl) -> str:
    return value


def _deserialize_json(data: str) -> WebvttDestinationStyleControl:
    return cast(WebvttDestinationStyleControl, data)
