"""Generated from Smithy shape ``com.amazonaws.lightsail#InstanceHealthSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.instance_health_summary

InstanceHealthSummaryList: TypeAlias = list[
    "capo_lightsail.types.instance_health_summary.InstanceHealthSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceHealthSummaryList:
    import capo_lightsail.types.instance_health_summary

    out: InstanceHealthSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.instance_health_summary._deserialize_aws_json_1_1(item)
        )
    return out
