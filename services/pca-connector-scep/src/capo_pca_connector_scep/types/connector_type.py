"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#ConnectorType``."""

from typing import Literal, TypeAlias, cast

ConnectorType: TypeAlias = Literal[
    "GENERAL_PURPOSE",
    "INTUNE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConnectorType:
    return cast(ConnectorType, data)
