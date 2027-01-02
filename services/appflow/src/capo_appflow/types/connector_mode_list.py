"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorModeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.connector_mode

ConnectorModeList: TypeAlias = list["capo_appflow.types.connector_mode.ConnectorMode"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorModeList:
    return [item for item in data if item is not None]
