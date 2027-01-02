"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CapabilityReportCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.capability_report_capability

CapabilityReportCapabilities: TypeAlias = list[
    "capo_iot_managed_integrations.types.capability_report_capability.CapabilityReportCapability"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityReportCapabilities) -> list:
    import capo_iot_managed_integrations.types.capability_report_capability

    out: list = []
    for item in value:
        out.append(
            capo_iot_managed_integrations.types.capability_report_capability._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> CapabilityReportCapabilities:
    import capo_iot_managed_integrations.types.capability_report_capability

    out: CapabilityReportCapabilities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.capability_report_capability._deserialize_json(
                item
            )
        )
    return out
