"""Generated from Smithy shape ``com.amazonaws.storagegateway#Gateways``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_info

Gateways: TypeAlias = list["capo_storage_gateway.types.gateway_info.GatewayInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Gateways:
    import capo_storage_gateway.types.gateway_info

    out: Gateways = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.gateway_info._deserialize_aws_json_1_1(item)
        )
    return out
