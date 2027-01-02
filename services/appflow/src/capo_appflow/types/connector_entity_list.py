"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.connector_entity

ConnectorEntityList: TypeAlias = list[
    "capo_appflow.types.connector_entity.ConnectorEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorEntityList:
    import capo_appflow.types.connector_entity

    out: ConnectorEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.connector_entity._deserialize_json(item))
    return out
