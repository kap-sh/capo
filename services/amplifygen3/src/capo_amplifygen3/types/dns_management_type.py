"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DnsManagementType``."""

from typing import Literal, TypeAlias, cast

DnsManagementType: TypeAlias = Literal[
    "ROUTE_53",
    "MANUAL",
    "NS_DELEGATION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DnsManagementType) -> str:
    return value


def _deserialize_json(data: str) -> DnsManagementType:
    return cast(DnsManagementType, data)
