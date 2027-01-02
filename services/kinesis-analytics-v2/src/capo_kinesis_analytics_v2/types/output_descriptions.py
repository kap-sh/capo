"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#OutputDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.output_description

OutputDescriptions: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.output_description.OutputDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OutputDescriptions:
    import capo_kinesis_analytics_v2.types.output_description

    out: OutputDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.output_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
