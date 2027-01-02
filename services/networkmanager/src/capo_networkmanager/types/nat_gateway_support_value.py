"""Generated from Smithy shape ``com.amazonaws.networkmanager#NatGatewaySupportValue``."""

from typing import Literal, TypeAlias

NatGatewaySupportValue: TypeAlias = Literal[
    "ENABLE",
    "DISABLE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NatGatewaySupportValue) -> str:
    return value
