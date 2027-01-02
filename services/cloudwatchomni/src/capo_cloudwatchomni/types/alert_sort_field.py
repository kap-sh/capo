"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AlertSortField``."""

from typing import Literal, TypeAlias

"""Field by which alerts can be sorted."""
AlertSortField: TypeAlias = Literal[
    "NAME",
    "STATE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlertSortField) -> str:
    return value
