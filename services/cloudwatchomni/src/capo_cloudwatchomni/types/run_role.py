"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RunRole``."""

from typing import Literal, TypeAlias, cast

"""Whether a run is the run under test or a live control run started for it."""
RunRole: TypeAlias = Literal[
    "TARGET",
    "CONTROL",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RunRole) -> str:
    return value


def deserialize_cbor(data: str) -> RunRole:
    return cast(RunRole, data)
