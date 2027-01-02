"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ConnectorDestinationListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.connector_destination_summary

ConnectorDestinationListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.connector_destination_summary.ConnectorDestinationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorDestinationListDefinition:
    import capo_iot_managed_integrations.types.connector_destination_summary

    out: ConnectorDestinationListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.connector_destination_summary._deserialize_json(
                item
            )
        )
    return out
