"""Generated from Smithy shape ``com.amazonaws.storagegateway#DeleteAutomaticTapeCreationPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn


class DeleteAutomaticTapeCreationPolicyInput(TypedDict, closed=True):
    gateway_arn: "capo_storage_gateway.types.gateway_arn.GatewayARN"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteAutomaticTapeCreationPolicyInput) -> dict:
    out: dict = {}
    out["GatewayARN"] = value["gateway_arn"]
    return out
