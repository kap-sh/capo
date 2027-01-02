"""Generated from Smithy shape ``com.amazonaws.storagegateway#SupportedGatewayCapacities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_capacity

SupportedGatewayCapacities: TypeAlias = list[
    "capo_storage_gateway.types.gateway_capacity.GatewayCapacity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SupportedGatewayCapacities:
    import capo_storage_gateway.types.gateway_capacity

    out: SupportedGatewayCapacities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.gateway_capacity._deserialize_aws_json_1_1(item)
        )
    return out
