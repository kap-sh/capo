"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryErrorCode``."""

from typing import Literal, TypeAlias, cast

"""A logical representation of the type of issue that occurred when attempting to access the underlying data"""
SpendSummaryErrorCode: TypeAlias = Literal[
    "ACCESS_DENIED",
    "DATA_UNAVAILABLE",
    "INTERNAL_ERROR",
    "THROTTLED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpendSummaryErrorCode) -> str:
    return value


def deserialize_cbor(data: str) -> SpendSummaryErrorCode:
    return cast(SpendSummaryErrorCode, data)
