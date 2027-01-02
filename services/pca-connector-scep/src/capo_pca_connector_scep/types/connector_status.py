"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#ConnectorStatus``."""

from typing import Literal, TypeAlias, cast

ConnectorStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "DELETING",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConnectorStatus:
    return cast(ConnectorStatus, data)
