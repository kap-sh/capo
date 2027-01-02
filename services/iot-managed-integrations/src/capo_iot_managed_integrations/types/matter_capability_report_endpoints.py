"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#MatterCapabilityReportEndpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.matter_capability_report_endpoint

MatterCapabilityReportEndpoints: TypeAlias = list[
    "capo_iot_managed_integrations.types.matter_capability_report_endpoint.MatterCapabilityReportEndpoint"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MatterCapabilityReportEndpoints) -> list:
    import capo_iot_managed_integrations.types.matter_capability_report_endpoint

    out: list = []
    for item in value:
        out.append(
            capo_iot_managed_integrations.types.matter_capability_report_endpoint._serialize_json(
                item
            )
        )
    return out
