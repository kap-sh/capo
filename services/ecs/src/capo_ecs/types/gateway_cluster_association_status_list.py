"""Generated from Smithy shape ``com.amazonaws.ecs#GatewayClusterAssociationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.gateway_cluster_association_status

GatewayClusterAssociationStatusList: TypeAlias = list[
    "capo_ecs.types.gateway_cluster_association_status.GatewayClusterAssociationStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GatewayClusterAssociationStatusList) -> list:
    import capo_ecs.types.gateway_cluster_association_status

    out: list = []
    for item in value:
        out.append(
            capo_ecs.types.gateway_cluster_association_status._serialize_aws_json_1_1(
                item
            )
        )
    return out
