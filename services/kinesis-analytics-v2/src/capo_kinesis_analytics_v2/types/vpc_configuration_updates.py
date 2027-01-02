"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#VpcConfigurationUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.vpc_configuration_update

VpcConfigurationUpdates: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.vpc_configuration_update.VpcConfigurationUpdate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VpcConfigurationUpdates) -> list:
    import capo_kinesis_analytics_v2.types.vpc_configuration_update

    out: list = []
    for item in value:
        out.append(
            capo_kinesis_analytics_v2.types.vpc_configuration_update._serialize_aws_json_1_1(
                item
            )
        )
    return out
