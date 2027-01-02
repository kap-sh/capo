"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#AdMarkerDash``."""

from typing import Literal, TypeAlias, cast

AdMarkerDash: TypeAlias = Literal[
    "BINARY",
    "XML",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AdMarkerDash) -> str:
    return value


def _deserialize_json(data: str) -> AdMarkerDash:
    return cast(AdMarkerDash, data)
