"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AlertSortOrder``."""

from typing import Literal, TypeAlias

"""Sort order for list results."""
AlertSortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlertSortOrder) -> str:
    return value
