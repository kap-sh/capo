"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeBandwidthRateLimitScheduleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.bandwidth_rate_limit_intervals
    import capo_storage_gateway.types.gateway_arn


class DescribeBandwidthRateLimitScheduleOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    bandwidth_rate_limit_intervals: NotRequired[
        "capo_storage_gateway.types.bandwidth_rate_limit_intervals.BandwidthRateLimitIntervals"
    ]
    """<p> An array that contains the bandwidth rate limit intervals for a tape or volume gateway. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeBandwidthRateLimitScheduleOutput:
    out: DescribeBandwidthRateLimitScheduleOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("BandwidthRateLimitIntervals") is not None:
        import capo_storage_gateway.types.bandwidth_rate_limit_intervals

        out["bandwidth_rate_limit_intervals"] = (
            capo_storage_gateway.types.bandwidth_rate_limit_intervals._deserialize_aws_json_1_1(
                data["BandwidthRateLimitIntervals"]
            )
        )
    return out
