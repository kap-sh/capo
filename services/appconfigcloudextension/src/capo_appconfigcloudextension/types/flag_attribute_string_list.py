"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#FlagAttributeStringList``."""

from typing import TypeAlias

FlagAttributeStringList: TypeAlias = list["str"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FlagAttributeStringList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> FlagAttributeStringList:
    return [item for item in data if item is not None]
