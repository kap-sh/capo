"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DomainConnectStatus``."""

from typing import Literal, TypeAlias, cast

DomainConnectStatus: TypeAlias = Literal[
    "SUPPORTED",
    "UNSUPPORTED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DomainConnectStatus:
    return cast(DomainConnectStatus, data)
