"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.tag_key
    import capo_cloudwatch_logs.types.tag_value

Tags: TypeAlias = dict[
    "capo_cloudwatch_logs.types.tag_key.TagKey",
    "capo_cloudwatch_logs.types.tag_value.TagValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: Tags) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> Tags:
    out: Tags = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
