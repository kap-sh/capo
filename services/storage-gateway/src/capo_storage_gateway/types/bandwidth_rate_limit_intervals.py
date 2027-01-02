"""Generated from Smithy shape ``com.amazonaws.storagegateway#BandwidthRateLimitIntervals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.bandwidth_rate_limit_interval

BandwidthRateLimitIntervals: TypeAlias = list[
    "capo_storage_gateway.types.bandwidth_rate_limit_interval.BandwidthRateLimitInterval"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BandwidthRateLimitIntervals) -> list:
    import capo_storage_gateway.types.bandwidth_rate_limit_interval

    out: list = []
    for item in value:
        out.append(
            capo_storage_gateway.types.bandwidth_rate_limit_interval._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> BandwidthRateLimitIntervals:
    import capo_storage_gateway.types.bandwidth_rate_limit_interval

    out: BandwidthRateLimitIntervals = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.bandwidth_rate_limit_interval._deserialize_aws_json_1_1(
                item
            )
        )
    return out
