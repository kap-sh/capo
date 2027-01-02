"""Generated from Smithy shape ``com.amazonaws.storagegateway#DisableGatewayInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn


class DisableGatewayInput(TypedDict, closed=True):
    gateway_arn: "capo_storage_gateway.types.gateway_arn.GatewayARN"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisableGatewayInput) -> dict:
    out: dict = {}
    out["GatewayARN"] = value["gateway_arn"]
    return out
