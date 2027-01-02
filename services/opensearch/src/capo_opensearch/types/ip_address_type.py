"""Generated from Smithy shape ``com.amazonaws.opensearch#IPAddressType``."""

from typing import Literal, TypeAlias, cast

IPAddressType: TypeAlias = Literal[
    "ipv4",
    "dualstack",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IPAddressType) -> str:
    return value


def _deserialize_json(data: str) -> IPAddressType:
    return cast(IPAddressType, data)
