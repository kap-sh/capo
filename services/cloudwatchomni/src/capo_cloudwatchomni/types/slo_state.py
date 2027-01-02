"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloState``."""

from typing import Literal, TypeAlias, cast

"""The state of an SLO."""
SloState: TypeAlias = Literal[
    "OK",
    "WARNING",
    "CRITICAL",
    "NODATA",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloState) -> str:
    return value


def _deserialize_cbor(data: str) -> SloState:
    return cast(SloState, data)
