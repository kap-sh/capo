"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#InputUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.input_update

InputUpdates: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.input_update.InputUpdate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputUpdates) -> list:
    import capo_kinesis_analytics_v2.types.input_update

    out: list = []
    for item in value:
        out.append(
            capo_kinesis_analytics_v2.types.input_update._serialize_aws_json_1_1(item)
        )
    return out
