"""Generated from Smithy shape ``com.amazonaws.ecs#GatewayRouteStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.gateway_route_status

GatewayRouteStatusList: TypeAlias = list[
    "capo_ecs.types.gateway_route_status.GatewayRouteStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GatewayRouteStatusList) -> list:
    import capo_ecs.types.gateway_route_status

    out: list = []
    for item in value:
        out.append(capo_ecs.types.gateway_route_status._serialize_aws_json_1_1(item))
    return out
