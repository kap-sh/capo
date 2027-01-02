"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DestinationListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.destination_summary

DestinationListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.destination_summary.DestinationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DestinationListDefinition:
    import capo_iot_managed_integrations.types.destination_summary

    out: DestinationListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.destination_summary._deserialize_json(
                item
            )
        )
    return out
