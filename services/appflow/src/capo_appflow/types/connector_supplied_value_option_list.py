"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorSuppliedValueOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.connector_supplied_value

ConnectorSuppliedValueOptionList: TypeAlias = list[
    "capo_appflow.types.connector_supplied_value.ConnectorSuppliedValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorSuppliedValueOptionList:
    return [item for item in data if item is not None]
