"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#MatterClusters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.matter_cluster

MatterClusters: TypeAlias = list[
    "capo_iot_managed_integrations.types.matter_cluster.MatterCluster"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MatterClusters) -> list:
    import capo_iot_managed_integrations.types.matter_cluster

    out: list = []
    for item in value:
        out.append(
            capo_iot_managed_integrations.types.matter_cluster._serialize_json(item)
        )
    return out


def _redact_sensitive(value: MatterClusters) -> list[Any]:
    import capo_iot_managed_integrations.types.matter_cluster

    return [
        capo_iot_managed_integrations.types.matter_cluster._redact_sensitive(item)
        for item in value
    ]
