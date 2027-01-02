"""Generated from Smithy shape ``com.amazonaws.storagegateway#UpdateBandwidthRateLimitScheduleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn


class UpdateBandwidthRateLimitScheduleOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateBandwidthRateLimitScheduleOutput:
    out: UpdateBandwidthRateLimitScheduleOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    return out
