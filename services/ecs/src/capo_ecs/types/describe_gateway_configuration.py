"""Generated from Smithy shape ``com.amazonaws.ecs#DescribeGatewayConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ecs.errors import DeserializationError
from capo_ecs.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ecs.types.describe_gateway_alb_configuration


class DescribeGatewayConfigurationHostSharedAlbMember(TypedDict, closed=True):
    hostSharedAlb: "capo_ecs.types.describe_gateway_alb_configuration.DescribeGatewayAlbConfiguration"


DescribeGatewayConfiguration: TypeAlias = (
    DescribeGatewayConfigurationHostSharedAlbMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeGatewayConfiguration:
    if data.get("hostSharedAlb") is not None:
        import capo_ecs.types.describe_gateway_alb_configuration

        return {
            "hostSharedAlb": capo_ecs.types.describe_gateway_alb_configuration._deserialize_aws_json_1_1(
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
            "DescribeGatewayConfiguration: no recognized variant key"
        )
