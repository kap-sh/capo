"""Generated from Smithy shape ``com.amazonaws.ecs#GatewayRouteResources``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ecs.errors import DeserializationError
from capo_ecs.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ecs.types.gateway_route_alb_resources_list


class GatewayRouteResourcesHostSharedAlbMember(TypedDict, closed=True):
    hostSharedAlb: (
        "capo_ecs.types.gateway_route_alb_resources_list.GatewayRouteAlbResourcesList"
    )


GatewayRouteResources: TypeAlias = (
    GatewayRouteResourcesHostSharedAlbMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GatewayRouteResources:
    if data.get("hostSharedAlb") is not None:
        import capo_ecs.types.gateway_route_alb_resources_list

        return {
            "hostSharedAlb": capo_ecs.types.gateway_route_alb_resources_list._deserialize_aws_json_1_1(
                data["hostSharedAlb"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("GatewayRouteResources: no recognized variant key")
