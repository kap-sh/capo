"""Generated from Smithy shape ``com.amazonaws.wickr#DataRetentionActionType``."""

from typing import Literal, TypeAlias

DataRetentionActionType: TypeAlias = Literal[
    "ENABLE",
    "DISABLE",
    "PUBKEY_MSG_ACK",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataRetentionActionType) -> str:
    return value
