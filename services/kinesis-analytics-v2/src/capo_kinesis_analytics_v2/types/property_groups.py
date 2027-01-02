"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#PropertyGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.property_group

PropertyGroups: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.property_group.PropertyGroup"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PropertyGroups) -> list:
    import capo_kinesis_analytics_v2.types.property_group

    out: list = []
    for item in value:
        out.append(
            capo_kinesis_analytics_v2.types.property_group._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PropertyGroups:
    import capo_kinesis_analytics_v2.types.property_group

    out: PropertyGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.property_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out
