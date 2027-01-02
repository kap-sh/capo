"""Generated from Smithy shape ``com.amazonaws.s3files#IpAddressType``."""

from typing import Literal, TypeAlias

IpAddressType: TypeAlias = Literal[
    "IPV4_ONLY",
    "IPV6_ONLY",
    "DUAL_STACK",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IpAddressType) -> str:
    return value
