"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ConnectorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.connector_item

ConnectorList: TypeAlias = list[
    "capo_iot_managed_integrations.types.connector_item.ConnectorItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorList:
    import capo_iot_managed_integrations.types.connector_item

    out: ConnectorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.connector_item._deserialize_json(item)
        )
    return out
