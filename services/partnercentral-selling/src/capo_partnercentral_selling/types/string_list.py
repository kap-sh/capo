"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#StringList``."""

from typing import TypeAlias

StringList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StringList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> StringList:
    return [item for item in data if item is not None]
