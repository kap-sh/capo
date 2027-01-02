"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TruncatedField``."""

from typing import Literal, TypeAlias

"""A turn field that was truncated."""
TruncatedField: TypeAlias = Literal[
    "input",
    "output",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TruncatedField) -> str:
    return value
