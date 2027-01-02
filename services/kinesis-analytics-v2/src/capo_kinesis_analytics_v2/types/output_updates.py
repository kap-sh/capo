"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#OutputUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.output_update

OutputUpdates: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.output_update.OutputUpdate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OutputUpdates) -> list:
    import capo_kinesis_analytics_v2.types.output_update

    out: list = []
    for item in value:
        out.append(
            capo_kinesis_analytics_v2.types.output_update._serialize_aws_json_1_1(item)
        )
    return out
