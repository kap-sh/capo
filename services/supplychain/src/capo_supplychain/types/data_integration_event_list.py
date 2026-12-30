"""Generated from Smithy shape ``com.amazonaws.supplychain#DataIntegrationEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_event

DataIntegrationEventList: TypeAlias = list[
    "capo_supplychain.types.data_integration_event.DataIntegrationEvent"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DataIntegrationEventList:
    import capo_supplychain.types.data_integration_event

    out: DataIntegrationEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_supplychain.types.data_integration_event.deserialize_json(item))
    return out
