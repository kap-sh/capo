"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#MatterCapabilityReportAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.matter_capability_report_attribute

MatterCapabilityReportAttributes: TypeAlias = list[
    "capo_iot_managed_integrations.types.matter_capability_report_attribute.MatterCapabilityReportAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MatterCapabilityReportAttributes) -> list:
    import capo_iot_managed_integrations.types.matter_capability_report_attribute

    out: list = []
    for item in value:
        out.append(
            capo_iot_managed_integrations.types.matter_capability_report_attribute._serialize_json(
                item
            )
        )
    return out
