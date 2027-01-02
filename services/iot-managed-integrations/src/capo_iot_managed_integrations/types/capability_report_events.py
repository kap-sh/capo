"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CapabilityReportEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.event_name

CapabilityReportEvents: TypeAlias = list[
    "capo_iot_managed_integrations.types.event_name.EventName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityReportEvents) -> list:
    return list(value)


def _deserialize_json(data: list) -> CapabilityReportEvents:
    return [item for item in data if item is not None]
