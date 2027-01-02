"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeltaMode``."""

from typing import Literal, TypeAlias, cast

"""How the change in a ControlBound is measured."""
DeltaMode: TypeAlias = Literal[
    "ABSOLUTE",
    "RATIO",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeltaMode) -> str:
    return value


def _deserialize_cbor(data: str) -> DeltaMode:
    return cast(DeltaMode, data)
