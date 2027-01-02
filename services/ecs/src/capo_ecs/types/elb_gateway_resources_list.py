"""Generated from Smithy shape ``com.amazonaws.ecs#ElbGatewayResourcesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.elb_gateway_resources

ElbGatewayResourcesList: TypeAlias = list[
    "capo_ecs.types.elb_gateway_resources.ElbGatewayResources"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ElbGatewayResourcesList:
    import capo_ecs.types.elb_gateway_resources

    out: ElbGatewayResourcesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.elb_gateway_resources._deserialize_aws_json_1_1(item))
    return out
