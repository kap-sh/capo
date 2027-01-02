"""Generated from Smithy shape ``com.amazonaws.quicksight#ActionConnectorErrorType``."""

from typing import Literal, TypeAlias, cast

ActionConnectorErrorType: TypeAlias = Literal["INTERNAL_FAILURE",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ActionConnectorErrorType:
    return cast(ActionConnectorErrorType, data)
