"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ErrorDetailsList``."""

from typing import TypeAlias

ErrorDetailsList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ErrorDetailsList:
    return [item for item in data if item is not None]
