"""Generated from Smithy shape ``com.amazonaws.ecs#GatewayStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.gateway_status

GatewayStatusList: TypeAlias = list["capo_ecs.types.gateway_status.GatewayStatus"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GatewayStatusList) -> list:
    import capo_ecs.types.gateway_status

    out: list = []
    for item in value:
        out.append(capo_ecs.types.gateway_status._serialize_aws_json_1_1(item))
    return out
