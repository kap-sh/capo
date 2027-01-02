"""Generated from Smithy shape ``com.amazonaws.cloudtrail#AggregationConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.aggregation_configuration

AggregationConfigurations: TypeAlias = list[
    "capo_cloudtrail.types.aggregation_configuration.AggregationConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AggregationConfigurations) -> list:
    import capo_cloudtrail.types.aggregation_configuration

    out: list = []
    for item in value:
        out.append(
            capo_cloudtrail.types.aggregation_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AggregationConfigurations:
    import capo_cloudtrail.types.aggregation_configuration

    out: AggregationConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.aggregation_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
