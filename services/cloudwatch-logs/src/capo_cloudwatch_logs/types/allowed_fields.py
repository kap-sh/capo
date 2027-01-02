"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#AllowedFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.record_field

AllowedFields: TypeAlias = list["capo_cloudwatch_logs.types.record_field.RecordField"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AllowedFields:
    import capo_cloudwatch_logs.types.record_field

    out: AllowedFields = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.record_field._deserialize_aws_json_1_1(item)
        )
    return out
