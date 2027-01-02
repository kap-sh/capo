"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#AddKeyEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.add_key_entry

AddKeyEntries: TypeAlias = list["capo_cloudwatch_logs.types.add_key_entry.AddKeyEntry"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddKeyEntries) -> list:
    import capo_cloudwatch_logs.types.add_key_entry

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.add_key_entry._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AddKeyEntries:
    import capo_cloudwatch_logs.types.add_key_entry

    out: AddKeyEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.add_key_entry._deserialize_aws_json_1_1(item)
        )
    return out
