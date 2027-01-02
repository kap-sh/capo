"""Generated from Smithy shape ``com.amazonaws.lightsail#DistributionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.lightsail_distribution

DistributionList: TypeAlias = list[
    "capo_lightsail.types.lightsail_distribution.LightsailDistribution"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DistributionList:
    import capo_lightsail.types.lightsail_distribution

    out: DistributionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.lightsail_distribution._deserialize_aws_json_1_1(item)
        )
    return out
