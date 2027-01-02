"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#FieldIndexes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.field_index

FieldIndexes: TypeAlias = list["capo_cloudwatch_logs.types.field_index.FieldIndex"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FieldIndexes:
    import capo_cloudwatch_logs.types.field_index

    out: FieldIndexes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.field_index._deserialize_aws_json_1_1(item)
        )
    return out
