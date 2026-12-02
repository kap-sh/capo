"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DomainConnectStatus``."""

from typing import Literal, TypeAlias, cast

DomainConnectStatus: TypeAlias = Literal[
    "SUPPORTED",
    "UNSUPPORTED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DomainConnectStatus) -> str:
    return value


def deserialize_json(data: str) -> DomainConnectStatus:
    return cast(DomainConnectStatus, data)
