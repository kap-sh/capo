"""Generated from Smithy shape ``com.amazonaws.lightsail#EstimatesByTime``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.estimate_by_time

EstimatesByTime: TypeAlias = list[
    "capo_lightsail.types.estimate_by_time.EstimateByTime"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EstimatesByTime:
    import capo_lightsail.types.estimate_by_time

    out: EstimatesByTime = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.estimate_by_time._deserialize_aws_json_1_1(item)
        )
    return out
