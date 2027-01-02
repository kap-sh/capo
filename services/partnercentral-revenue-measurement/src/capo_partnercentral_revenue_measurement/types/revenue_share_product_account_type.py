"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareProductAccountType``."""

from typing import Literal, TypeAlias, cast

RevenueShareProductAccountType: TypeAlias = Literal[
    "DEPLOYMENT",
    "ORGANIZATION",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RevenueShareProductAccountType) -> str:
    return value


def _deserialize_cbor(data: str) -> RevenueShareProductAccountType:
    return cast(RevenueShareProductAccountType, data)
