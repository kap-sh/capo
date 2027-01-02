"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListAutomaticTapeCreationPoliciesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn


class ListAutomaticTapeCreationPoliciesInput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAutomaticTapeCreationPoliciesInput) -> dict:
    out: dict = {}
    if "gateway_arn" in value:
        out["GatewayARN"] = value["gateway_arn"]
    return out
