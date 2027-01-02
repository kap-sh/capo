"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#MatterCapabilityReportClusters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.matter_capability_report_cluster

MatterCapabilityReportClusters: TypeAlias = list[
    "capo_iot_managed_integrations.types.matter_capability_report_cluster.MatterCapabilityReportCluster"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MatterCapabilityReportClusters) -> list:
    import capo_iot_managed_integrations.types.matter_capability_report_cluster

    out: list = []
    for item in value:
        out.append(
            capo_iot_managed_integrations.types.matter_capability_report_cluster._serialize_json(
                item
            )
        )
    return out
