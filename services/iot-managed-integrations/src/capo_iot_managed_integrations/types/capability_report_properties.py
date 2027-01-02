"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CapabilityReportProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.property_name

CapabilityReportProperties: TypeAlias = list[
    "capo_iot_managed_integrations.types.property_name.PropertyName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityReportProperties) -> list:
    return list(value)


def _deserialize_json(data: list) -> CapabilityReportProperties:
    return [item for item in data if item is not None]
