"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorEntityFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.connector_entity_field

ConnectorEntityFieldList: TypeAlias = list[
    "capo_appflow.types.connector_entity_field.ConnectorEntityField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorEntityFieldList:
    import capo_appflow.types.connector_entity_field

    out: ConnectorEntityFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.connector_entity_field._deserialize_json(item))
    return out
