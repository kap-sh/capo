"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LowerCaseStringWithKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.with_key

LowerCaseStringWithKeys: TypeAlias = list["capo_cloudwatch_logs.types.with_key.WithKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LowerCaseStringWithKeys) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> LowerCaseStringWithKeys:
    return [item for item in data if item is not None]
