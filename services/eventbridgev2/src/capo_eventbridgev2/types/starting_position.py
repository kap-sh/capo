"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#StartingPosition``."""

from typing import Literal, TypeAlias, cast

"""<p>Starting position for a subscriber.</p>"""
StartingPosition: TypeAlias = Literal[
    "LATEST",
    "POINT_IN_TIME",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartingPosition) -> str:
    return value


def _deserialize_cbor(data: str) -> StartingPosition:
    return cast(StartingPosition, data)
