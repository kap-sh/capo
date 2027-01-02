"""Generated from Smithy shape ``com.amazonaws.odb#WeeksOfMonth``."""

from typing import TypeAlias

WeeksOfMonth: TypeAlias = list["int"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WeeksOfMonth) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> WeeksOfMonth:
    return [item for item in data if item is not None]
