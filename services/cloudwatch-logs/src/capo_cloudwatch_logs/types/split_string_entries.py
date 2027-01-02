"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#SplitStringEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.split_string_entry

SplitStringEntries: TypeAlias = list[
    "capo_cloudwatch_logs.types.split_string_entry.SplitStringEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SplitStringEntries) -> list:
    import capo_cloudwatch_logs.types.split_string_entry

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.split_string_entry._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SplitStringEntries:
    import capo_cloudwatch_logs.types.split_string_entry

    out: SplitStringEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.split_string_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
