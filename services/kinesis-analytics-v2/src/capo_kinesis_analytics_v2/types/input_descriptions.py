"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#InputDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.input_description

InputDescriptions: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.input_description.InputDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InputDescriptions:
    import capo_kinesis_analytics_v2.types.input_description

    out: InputDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.input_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
