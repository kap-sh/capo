"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

WafStatusReasonCode: TypeAlias = Literal[
    "WEBACL_NOT_FOUND",
    "ASSOCIATION_LIMIT_EXCEEDED",
    "FIREWALL_UPDATE_TIMEOUT",
    "FIREWALL_UPDATE_FAILED",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: WafStatusReasonCode) -> str:
    return value


def deserialize_json(data: str) -> WafStatusReasonCode:
    return cast(WafStatusReasonCode, data)
