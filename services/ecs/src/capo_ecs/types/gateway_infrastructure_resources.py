"""Generated from Smithy shape ``com.amazonaws.ecs#GatewayInfrastructureResources``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ecs.errors import DeserializationError
from capo_ecs.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ecs.types.elb_gateway_resources_list


class GatewayInfrastructureResourcesHostSharedAlbMember(TypedDict, closed=True):
    hostSharedAlb: "capo_ecs.types.elb_gateway_resources_list.ElbGatewayResourcesList"


GatewayInfrastructureResources: TypeAlias = (
    GatewayInfrastructureResourcesHostSharedAlbMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GatewayInfrastructureResources:
    if data.get("hostSharedAlb") is not None:
        import capo_ecs.types.elb_gateway_resources_list

        return {
            "hostSharedAlb": capo_ecs.types.elb_gateway_resources_list._deserialize_aws_json_1_1(
                data["hostSharedAlb"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "GatewayInfrastructureResources: no recognized variant key"
        )
