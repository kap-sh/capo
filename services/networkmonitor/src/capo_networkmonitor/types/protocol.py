"""Generated from Smithy shape ``com.amazonaws.networkmonitor#Protocol``."""

from typing import Literal, TypeAlias, cast

Protocol: TypeAlias = Literal[
    "TCP",
    "ICMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Protocol) -> str:
    return value


def _deserialize_json(data: str) -> Protocol:
    return cast(Protocol, data)
