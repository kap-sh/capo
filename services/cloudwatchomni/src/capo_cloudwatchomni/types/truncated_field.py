"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TruncatedField``."""

from typing import Literal, TypeAlias, cast

"""A turn field that was truncated."""
TruncatedField: TypeAlias = Literal[
    "input",
    "output",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TruncatedField) -> str:
    return value


def deserialize_cbor(data: str) -> TruncatedField:
    return cast(TruncatedField, data)
