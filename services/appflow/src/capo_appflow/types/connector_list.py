"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.connector_detail

ConnectorList: TypeAlias = list["capo_appflow.types.connector_detail.ConnectorDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorList:
    import capo_appflow.types.connector_detail

    out: ConnectorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.connector_detail._deserialize_json(item))
    return out
