"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#VpcConfigurationDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.vpc_configuration_description

VpcConfigurationDescriptions: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.vpc_configuration_description.VpcConfigurationDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VpcConfigurationDescriptions:
    import capo_kinesis_analytics_v2.types.vpc_configuration_description

    out: VpcConfigurationDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.vpc_configuration_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
